"""Keep page source bound to the final review as the normal deployment branch is prepared."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys


def git(root, *args):
    return subprocess.check_output(['git', *args], cwd=root, stderr=subprocess.PIPE)


def exact_file(root, ref):
    path = (root/ref['path']).resolve()
    if not path.is_relative_to(root/'reports'):
        raise ValueError('Release evidence must be an internal report')
    if path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == ref['sha256']:
        return path
    cached = root/'reports/content-review-evidence'/(ref['sha256']+path.suffix)
    if not cached.is_file() or hashlib.sha256(cached.read_bytes()).hexdigest() != ref['sha256']:
        for archive_ref in (
            'refs/heads/automation/content-review-journals',
            'refs/remotes/origin/automation/content-review-journals',
        ):
            blob = _git_blob_or_none(root, archive_ref + ':artifacts/' + str(ref.get('sha256', '')))
            if blob is not None and hashlib.sha256(blob).hexdigest() == ref.get('sha256'):
                cached.parent.mkdir(parents=True, exist_ok=True)
                cached.write_bytes(blob)
                return cached
        raise ValueError('Restore the signed review evidence '+ref['path']+' before publishing')
    return cached


def snapshot_preserves_all(snapshot, boundary, path, reqs):
    ref = boundary.get(path, {}).get('artifact')
    if not ref:
        return None
    canon = snapshot.get('manifest', {}).get('canonicalBase', '').rstrip('/')
    if not reqs or canon != reqs[0]['canonicalBase']:
        return None
    by_route = {r['path'].rstrip('/'): r for r in snapshot.get('routes', [])}
    for req in reqs:
        if req['canonicalBase'] != canon:
            return None
        row = by_route.get(req['route'])
        if (row is None
            or row.get('fingerprint') != req['fingerprint']
            or row.get('textSha256') != req['textSha256']
            or row.get('semantic') != req['semantic']):
            return None
    return ref


def _git_blob_or_none(root, spec):
    kind = subprocess.run(['git', 'cat-file', '-t', spec], cwd=root, capture_output=True, text=True)
    if kind.returncode != 0 or kind.stdout.strip() != 'blob':
        return None
    return git(root, 'show', spec)


def _durable_journal_bytes(root, rel_journal_path):
    """Return bytes of rel_journal_path stored on automation/content-review-journals, if any."""
    journal_key = Path(rel_journal_path).stem
    for ref in (
        'refs/heads/automation/content-review-journals',
        'refs/remotes/origin/automation/content-review-journals',
    ):
        state_raw = _git_blob_or_none(root, ref + ':state.json')
        if not state_raw:
            continue
        try:
            state = json.loads(state_raw)
            rj = (state.get('reviewJournals') or {}).get(journal_key) or {}
            blob_sha = rj.get('head') or (rj.get('artifacts') or {}).get(rel_journal_path)
            if not blob_sha:
                for entry in (state.get('reviewJournals') or {}).values():
                    if isinstance(entry, dict) and rel_journal_path in (entry.get('artifacts') or {}):
                        blob_sha = entry['artifacts'][rel_journal_path]
                        break
            if blob_sha:
                art = _git_blob_or_none(root, ref + ':artifacts/' + blob_sha)
                if art is not None:
                    return art
        except Exception:
            pass
    return None


def _event_job_id(events):
    for ev in reversed(events):
        jid = (ev.get('data') or {}).get('jobId') or ev.get('jobId')
        if isinstance(jid, str) and jid:
            return jid
    return None


def _resolve_merge_base(root, recorded_base, fallback_base):
    for cand in (recorded_base, fallback_base):
        if not cand:
            continue
        res = subprocess.run(['git', 'merge-base', cand, 'origin/main'], cwd=root, capture_output=True, text=True)
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout.strip()
    return fallback_base


def _index_row_key(row):
    if not isinstance(row, dict):
        return None
    for field in ('u', 'url', 'path', 'route', 'href', 'slug'):
        val = row.get(field)
        if isinstance(val, str) and val.strip():
            s = val.strip()
            return (s.rstrip('/') or '/') if s.startswith('/') else s
    return None


def _merge_json_index_entries(base_bytes, orig_bytes, exp_bytes):
    """Fail-closed 3-way structural merge for JSON index arrays keyed by route/slug."""
    try:
        b_arr = json.loads(base_bytes.decode('utf-8')) if base_bytes.strip() else []
        o_arr = json.loads(orig_bytes.decode('utf-8'))
        e_arr = json.loads(exp_bytes.decode('utf-8'))
    except Exception:
        return None
    if not (isinstance(b_arr, list) and isinstance(o_arr, list) and isinstance(e_arr, list)):
        return None
    b_map = {_index_row_key(x): x for x in b_arr}
    o_map = {_index_row_key(x): x for x in o_arr}
    e_map = {_index_row_key(x): x for x in e_arr}
    if (
        None in b_map or None in o_map or None in e_map
        or len(b_map) != len(b_arr) or len(o_map) != len(o_arr) or len(e_map) != len(e_arr)
    ):
        return None
    orig_changed = {k for k in set(o_map) | set(b_map) if o_map.get(k) != b_map.get(k)}
    exp_changed = {k for k in set(e_map) | set(b_map) if e_map.get(k) != b_map.get(k)}
    for k in orig_changed & exp_changed:
        if o_map.get(k) != e_map.get(k):
            return None
    merged = []
    seen = set()
    for row in o_arr:
        k = _index_row_key(row)
        seen.add(k)
        if k in exp_changed and k not in orig_changed:
            if k in e_map:
                merged.append(e_map[k])
        else:
            merged.append(row)
    for row in e_arr:
        k = _index_row_key(row)
        if k not in seen and k in (exp_changed - orig_changed):
            seen.add(k)
            merged.append(row)
    orig_text = orig_bytes.decode('utf-8')
    trailing_nl = '\n' if orig_text.endswith('\n') else ''
    if '\n' not in orig_text.strip():
        out = json.dumps(merged, ensure_ascii=False, separators=(',', ':'))
    else:
        out = json.dumps(merged, ensure_ascii=False, indent=2)
    return (out + trailing_nl).encode('utf-8')


def _parse_ts_record_map(text):
    """Parse `... export const NAME[: Type] = { ... }; <suffix>` into (header, entries, footer)."""
    import re
    m = re.search(r'\bexport\s+const\s+\w+(?:\s*:\s*[^=]+)?\s*=\s*\{', text)
    if not m:
        return None
    brace_open = m.end() - 1
    n = len(text)
    i = brace_open + 1
    depth = 1
    in_str = None
    escape = False
    while i < n and depth > 0:
        c = text[i]
        if in_str:
            if escape:
                escape = False
            elif c == '\\':
                escape = True
            elif c == in_str:
                in_str = None
            i += 1
            continue
        if c in ('"', "'", '`'):
            if c == '`':
                return None
            in_str = c
            i += 1
            continue
        if text.startswith('//', i):
            nl = text.find('\n', i + 2)
            i = n if nl < 0 else nl + 1
            continue
        if text.startswith('/*', i):
            end = text.find('*/', i + 2)
            if end < 0:
                return None
            i = end + 2
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                break
        i += 1
    if depth != 0:
        return None
    brace_close = i
    j = brace_close + 1
    while j < n and text[j] in ' \t':
        j += 1
    if j < n and text[j] == ';':
        j += 1
    header = text[:brace_open + 1]
    body = text[brace_open + 1:brace_close]
    footer = text[brace_close:j] + text[j:]
    # Scan top-level `"key": { ... },` or `ident: { ... },` entries inside body
    entries = []
    k = 0
    bn = len(body)
    while k < bn:
        while k < bn and body[k] in ' \t\r\n,':
            k += 1
        if k < bn and body.startswith('//', k):
            nl = body.find('\n', k + 2)
            k = bn if nl < 0 else nl + 1
            continue
        if k < bn and body.startswith('/*', k):
            end = body.find('*/', k + 2)
            if end < 0:
                return None
            k = end + 2
            continue
        if k >= bn:
            break
        entry_start = k
        if body[k] in ('"', "'"):
            q = body[k]
            k += 1
            key_chars = []
            esc = False
            while k < bn:
                ch = body[k]
                if esc:
                    key_chars.append(ch)
                    esc = False
                elif ch == '\\':
                    esc = True
                elif ch == q:
                    k += 1
                    break
                else:
                    key_chars.append(ch)
                k += 1
            entry_key = ''.join(key_chars)
        else:
            km = re.match(r'[A-Za-z0-9_$-]+', body[k:])
            if not km:
                return None
            entry_key = km.group(0)
            k += len(entry_key)
        while k < bn and body[k] in ' \t\r\n':
            k += 1
        if k >= bn or body[k] != ':':
            return None
        k += 1
        while k < bn and body[k] in ' \t\r\n':
            k += 1
        if k >= bn:
            return None
        val_depth = 0
        val_in_str = None
        val_esc = False
        while k < bn:
            ch = body[k]
            if val_in_str:
                if val_esc:
                    val_esc = False
                elif ch == '\\':
                    val_esc = True
                elif ch == val_in_str:
                    val_in_str = None
                k += 1
                continue
            if ch in ('"', "'", '`'):
                if ch == '`':
                    return None
                val_in_str = ch
                k += 1
                continue
            if body.startswith('//', k):
                nl = body.find('\n', k + 2)
                k = bn if nl < 0 else nl + 1
                continue
            if body.startswith('/*', k):
                end = body.find('*/', k + 2)
                if end < 0:
                    return None
                k = end + 2
                continue
            if ch in '{[(':
                val_depth += 1
            elif ch in '}])':
                val_depth -= 1
                if val_depth < 0:
                    return None
            elif ch == ',' and val_depth == 0:
                k += 1
                break
            k += 1
        if val_depth != 0 or val_in_str is not None:
            return None
        raw_entry = body[entry_start:k].strip().rstrip(',')
        entries.append((entry_key, raw_entry))
    keys = [key for key, _ in entries]
    if len(keys) != len(set(keys)):
        return None
    return header, entries, footer


def _is_ts_record_map_path(name):
    return (
        name in ('src/utils/reviewerNotes.ts', 'src/data/reviewer-notes.ts', 'lib/reviewer-notes.ts')
        or name.endswith(('/reviewer-notes.ts', '/reviewerNotes.ts'))
    )


def _is_py_record_map_path(name):
    return (
        name in ('src/reviewer_notes.py', 'src/data/reviewer_notes.py', 'lib/reviewer_notes.py')
        or name.endswith('/reviewer_notes.py')
    )


def _is_record_map_path(name):
    return _is_ts_record_map_path(name) or _is_py_record_map_path(name)


def _norm_ts_entry(raw_entry):
    import re
    return re.sub(r'\s+', ' ', raw_entry).strip()


def _parse_py_record_map(text):
    """Parse a Python REVIEWER_NOTES dict-literal module into (header, entries, footer)."""
    import ast
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return None
    raw_bytes = text.encode('utf-8')
    byte_lines = raw_bytes.splitlines(keepends=True)
    line_starts = [0]
    for bl in byte_lines:
        line_starts.append(line_starts[-1] + len(bl))

    def _byte_off(lineno, col_offset):
        if lineno < 1 or lineno > len(line_starts):
            return None
        return line_starts[lineno - 1] + col_offset

    dict_nodes = []
    for node in tree.body:
        if (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
            and isinstance(node.value, ast.Dict)
        ):
            dict_nodes.append((node.targets[0].id, node.value))
        elif (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and isinstance(node.value, ast.Dict)
        ):
            dict_nodes.append((node.target.id, node.value))
    named = [d for var_name, d in dict_nodes if var_name == 'REVIEWER_NOTES']
    if len(named) == 1:
        dict_node = named[0]
    elif len(named) == 0 and len(dict_nodes) == 1:
        dict_node = dict_nodes[0][1]
    else:
        return None

    dict_start = _byte_off(dict_node.lineno, dict_node.col_offset)
    dict_end = _byte_off(dict_node.end_lineno, dict_node.end_col_offset)
    if dict_start is None or dict_end is None:
        return None
    if raw_bytes[dict_start:dict_start + 1] != b'{' or raw_bytes[dict_end - 1:dict_end] != b'}':
        return None

    header = raw_bytes[:dict_start + 1].decode('utf-8')
    footer = raw_bytes[dict_end - 1:].decode('utf-8')
    entries = []
    prev_end = dict_start + 1
    for k_node, v_node in zip(dict_node.keys, dict_node.values):
        if k_node is None or not isinstance(k_node, ast.Constant) or not isinstance(k_node.value, str):
            return None
        k_start = _byte_off(k_node.lineno, k_node.col_offset)
        v_end = _byte_off(v_node.end_lineno, v_node.end_col_offset)
        if k_start is None or v_end is None or k_start < prev_end or v_end > dict_end - 1:
            return None
        gap = raw_bytes[prev_end:k_start].decode('utf-8')
        if gap.strip().strip(','):
            return None
        raw_entry = raw_bytes[k_start:v_end].decode('utf-8').strip().rstrip(',')
        entries.append((k_node.value, raw_entry))
        prev_end = v_end

    tail_gap = raw_bytes[prev_end:dict_end - 1].decode('utf-8')
    if tail_gap.strip().strip(','):
        return None
    keys = [key for key, _ in entries]
    if len(keys) != len(set(keys)):
        return None
    return header, entries, footer


def _record_map_parser_and_indent(name):
    if _is_py_record_map_path(name):
        return _parse_py_record_map, '    ', True
    return _parse_ts_record_map, '  ', False


def _record_maps_equal_with(a_bytes, b_bytes, parse_fn):
    try:
        a_parsed = parse_fn(a_bytes.decode('utf-8'))
        b_parsed = parse_fn(b_bytes.decode('utf-8'))
    except UnicodeDecodeError:
        return False
    if a_parsed is None or b_parsed is None:
        return False
    a_hdr, a_entries, a_ftr = a_parsed
    b_hdr, b_entries, b_ftr = b_parsed
    return (
        a_hdr.strip() == b_hdr.strip()
        and a_ftr.strip() == b_ftr.strip()
        and [(k, _norm_ts_entry(v)) for k, v in a_entries] == [(k, _norm_ts_entry(v)) for k, v in b_entries]
    )


def _ts_record_maps_equal(a_bytes, b_bytes):
    return _record_maps_equal_with(a_bytes, b_bytes, _parse_ts_record_map)


def _record_maps_equal(name, a_bytes, b_bytes):
    parse_fn, _, _ = _record_map_parser_and_indent(name)
    return _record_maps_equal_with(a_bytes, b_bytes, parse_fn)


def _merge_record_map_entries(base_bytes, orig_bytes, exp_bytes, parse_fn, indent='  ', validate_syntax=False):
    """Fail-closed 3-way merge for TypeScript or Python route->note record maps."""
    import ast
    try:
        b_parsed = parse_fn(base_bytes.decode('utf-8'))
        o_parsed = parse_fn(orig_bytes.decode('utf-8'))
        e_parsed = parse_fn(exp_bytes.decode('utf-8'))
    except UnicodeDecodeError:
        return None
    if not b_parsed or not o_parsed or not e_parsed:
        return None
    b_hdr, b_entries, b_ftr = b_parsed
    o_hdr, o_entries, o_ftr = o_parsed
    e_hdr, e_entries, e_ftr = e_parsed
    if b_hdr.strip() != o_hdr.strip() and b_hdr.strip() != e_hdr.strip() and o_hdr.strip() != e_hdr.strip():
        return None
    if b_ftr.strip() != o_ftr.strip() and b_ftr.strip() != e_ftr.strip() and o_ftr.strip() != e_ftr.strip():
        return None
    merged_hdr = e_hdr if o_hdr.strip() == b_hdr.strip() else o_hdr
    merged_ftr = e_ftr if o_ftr.strip() == b_ftr.strip() else o_ftr
    b_map = {k: v for k, v in b_entries}
    o_map = {k: v for k, v in o_entries}
    e_map = {k: v for k, v in e_entries}
    orig_changed = {
        k for k in set(o_map) | set(b_map)
        if _norm_ts_entry(o_map.get(k, '')) != _norm_ts_entry(b_map.get(k, ''))
        or (k in o_map) != (k in b_map)
    }
    exp_changed = {
        k for k in set(e_map) | set(b_map)
        if _norm_ts_entry(e_map.get(k, '')) != _norm_ts_entry(b_map.get(k, ''))
        or (k in e_map) != (k in b_map)
    }
    for k in orig_changed & exp_changed:
        if (k in o_map) != (k in e_map) or _norm_ts_entry(o_map.get(k, '')) != _norm_ts_entry(e_map.get(k, '')):
            return None
    merged_entries = []
    seen = set()
    for k, v in o_entries:
        seen.add(k)
        if k in exp_changed and k not in orig_changed:
            if k in e_map:
                merged_entries.append((k, e_map[k]))
        else:
            merged_entries.append((k, v))
    for k, v in e_entries:
        if k not in seen and k in (exp_changed - orig_changed):
            seen.add(k)
            merged_entries.append((k, v))
    body_text = ',\n'.join(indent + val.lstrip() for _, val in merged_entries)
    if merged_entries:
        body_text = '\n' + body_text + ',\n'
    out = merged_hdr + body_text + merged_ftr.lstrip('\r\n')
    if parse_fn(out) is None:
        return None
    if validate_syntax:
        try:
            ast.parse(out)
        except SyntaxError:
            return None
    return out.encode('utf-8')


def _merge_ts_record_entries(base_bytes, orig_bytes, exp_bytes):
    """Fail-closed 3-way merge for TypeScript object-map files like src/data/reviewer-notes.ts."""
    return _merge_record_map_entries(base_bytes, orig_bytes, exp_bytes, _parse_ts_record_map, indent='  ', validate_syntax=False)


def _merge_py_record_entries(base_bytes, orig_bytes, exp_bytes):
    """Fail-closed 3-way merge for Python dict-map files like src/reviewer_notes.py."""
    return _merge_record_map_entries(base_bytes, orig_bytes, exp_bytes, _parse_py_record_map, indent='    ', validate_syntax=True)


def _parse_python_top_level_units(text):
    """Parse a Python page-registry module (e.g. scripts/generate_seo_pages.py) into an immutable
    prelude + ordered unique top-level `(unit_key, raw_block)` definitions.
    Bundles a `def _register_foo(): ...` function together with its immediately following
    `_register_foo()` invocation and leading `#` comment lines so concurrent routine batch appends
    merge cleanly while any overlapping edit to the same function/class/variable fails closed."""
    import ast
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return None
    if not tree.body:
        return None
    lines = text.splitlines(keepends=True)
    n_body = len(tree.body)

    # Determine start line (0-indexed) of each AST statement including contiguous leading `#` comments
    raw_starts = []
    for idx, node in enumerate(tree.body):
        start_ln = (getattr(node, 'decorator_list', None) and node.decorator_list[0].lineno or node.lineno) - 1
        prev_end = (tree.body[idx - 1].end_lineno) if idx > 0 else 0
        while start_ln > prev_end:
            cand = lines[start_ln - 1].strip()
            if cand.startswith('#'):
                start_ln -= 1
            else:
                break
        raw_starts.append(start_ln)

    # Identify first keyed definition (FunctionDef / ClassDef / single-Name Assign / AnnAssign / _register)
    def _node_key(node):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return f'fn:{node.name}', node.name, True
        if isinstance(node, ast.ClassDef):
            return f'cls:{node.name}', None, True
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            return f'var:{node.targets[0].id}', None, True
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            return f'var:{node.target.id}', None, True
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name):
            if node.value.func.id == '_register':
                for kw in node.value.keywords:
                    if kw.arg == 'path' and isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, str):
                        return f'reg:{kw.value.value}', None, True
        import hashlib
        digest = hashlib.sha256(ast.dump(node, include_attributes=False).encode('utf-8')).hexdigest()[:16]
        return f'stmt:{digest}', None, False

    first_def_idx = None
    for idx, node in enumerate(tree.body):
        ukey, _, strict_unique = _node_key(node)
        if strict_unique:
            first_def_idx = idx
            break
    if first_def_idx is None:
        return None

    prelude = ''.join(lines[:raw_starts[first_def_idx]])
    units = []
    seen_keys = set()
    i = first_def_idx
    while i < n_body:
        node = tree.body[i]
        ukey, fn_name, _ = _node_key(node)
        if ukey is None:
            return None
        if ukey in seen_keys:
            suffix = 2
            while f'{ukey}#{suffix}' in seen_keys:
                suffix += 1
            ukey = f'{ukey}#{suffix}'
        seen_keys.add(ukey)
        next_i = i + 1
        # Bundle immediately following top-level `_register_foo()` call with `def _register_foo():`
        if (
            fn_name
            and next_i < n_body
            and isinstance(tree.body[next_i], ast.Expr)
            and isinstance(tree.body[next_i].value, ast.Call)
            and isinstance(tree.body[next_i].value.func, ast.Name)
            and tree.body[next_i].value.func.id == fn_name
            and not tree.body[next_i].value.args
            and not tree.body[next_i].value.keywords
        ):
            next_i += 1
        seg_start = raw_starts[i]
        seg_end = raw_starts[next_i] if next_i < n_body else len(lines)
        block = ''.join(lines[seg_start:seg_end]).strip('\r\n')
        units.append((ukey, block))
        i = next_i
    return prelude, units


def _merge_python_page_registry(base_bytes, orig_bytes, exp_bytes):
    """Fail-closed AST-verified 3-way merge for Python page-registry modules (scripts/generate_seo_pages.py)."""
    import ast
    try:
        b_parsed = _parse_python_top_level_units(base_bytes.decode('utf-8'))
        o_parsed = _parse_python_top_level_units(orig_bytes.decode('utf-8'))
        e_parsed = _parse_python_top_level_units(exp_bytes.decode('utf-8'))
    except UnicodeDecodeError:
        return None
    if not b_parsed or not o_parsed or not e_parsed:
        return None
    b_pre, b_units = b_parsed
    o_pre, o_units = o_parsed
    e_pre, e_units = e_parsed
    if b_pre.strip() != o_pre.strip() and b_pre.strip() != e_pre.strip() and o_pre.strip() != e_pre.strip():
        return None
    merged_pre = e_pre if o_pre.strip() == b_pre.strip() else o_pre
    b_map = dict(b_units)
    o_map = dict(o_units)
    e_map = dict(e_units)
    orig_changed = {
        k for k in (set(o_map) | set(b_map))
        if (k in o_map) != (k in b_map) or o_map.get(k, '').strip() != b_map.get(k, '').strip()
    }
    exp_changed = {
        k for k in (set(e_map) | set(b_map))
        if (k in e_map) != (k in b_map) or e_map.get(k, '').strip() != b_map.get(k, '').strip()
    }
    for k in (orig_changed & exp_changed):
        if (k in o_map) != (k in e_map) or o_map.get(k, '').strip() != e_map.get(k, '').strip():
            return None
    merged_blocks = []
    seen = set()
    for k, blk in o_units:
        seen.add(k)
        if k in exp_changed and k not in orig_changed:
            if k in e_map:
                merged_blocks.append((k, e_map[k]))
        else:
            merged_blocks.append((k, blk))
    for k, blk in e_units:
        if k not in seen and k in (exp_changed - orig_changed):
            seen.add(k)
            merged_blocks.append((k, blk))
    out_text = merged_pre.rstrip('\r\n') + '\n\n\n' + '\n\n\n'.join(blk for _, blk in merged_blocks) + '\n'
    try:
        ast.parse(out_text)
    except SyntaxError:
        return None
    reparsed = _parse_python_top_level_units(out_text)
    if reparsed is None or [k for k, _ in reparsed[1]] != [k for k, _ in merged_blocks]:
        return None
    return out_text.encode('utf-8')


def _three_way_integrate_reviewed(root, name, expected, merge_base):
    origin_bytes = _git_blob_or_none(root, 'origin/main:' + name)
    if origin_bytes is None:
        return None
    base_bytes = _git_blob_or_none(root, merge_base + ':' + name) if merge_base else None
    if base_bytes is None:
        return expected if origin_bytes == expected else None
    if b'\0' in expected or b'\0' in base_bytes or b'\0' in origin_bytes:
        return None
    import tempfile
    with tempfile.TemporaryDirectory(prefix='final-reviewed-merge-') as td:
        td_path = Path(td)
        exp_p, base_p, orig_p = td_path / 'expected', td_path / 'base', td_path / 'origin'
        exp_p.write_bytes(expected)
        base_p.write_bytes(base_bytes)
        orig_p.write_bytes(origin_bytes)
        merged = subprocess.run(
            ['git', 'merge-file', '-p', str(exp_p), str(base_p), str(orig_p)],
            capture_output=True,
            timeout=60,
        )
        if merged.returncode == 0:
            return merged.stdout
        if name == 'data/pages.generated.ts':
            for mp in (
                root / '.claude/scripts/merge-pages-generated.py',
                Path(__file__).resolve().parents[1] / 'scripts/merge-pages-generated.py',
            ):
                if mp.is_file():
                    out_p = td_path / 'out.ts'
                    mp_res = subprocess.run(
                        [sys.executable, str(mp), '--base', str(base_p), '--ours', str(orig_p), '--theirs', str(exp_p), '--output', str(out_p)],
                        capture_output=True,
                        timeout=60,
                    )
                    if mp_res.returncode == 0 and out_p.is_file():
                        return out_p.read_bytes()
        if name == 'public/search-index.json' or name.endswith('/search-index.json'):
            res_idx = _merge_json_index_entries(base_bytes, origin_bytes, expected)
            if res_idx is not None:
                return res_idx
        if _is_ts_record_map_path(name):
            res_ts = _merge_ts_record_entries(base_bytes, origin_bytes, expected)
            if res_ts is not None:
                return res_ts
        if _is_py_record_map_path(name):
            res_py_map = _merge_py_record_entries(base_bytes, origin_bytes, expected)
            if res_py_map is not None:
                return res_py_map
        if name == 'scripts/generate_seo_pages.py' or name.endswith('/generate_seo_pages.py'):
            res_py = _merge_python_page_registry(base_bytes, origin_bytes, expected)
            if res_py is not None:
                return res_py
        return None


def prepare(root, base, dry_run=False):
    changed = set(git(root,'diff','--name-only','-z','--diff-filter=ACMR','origin/main','HEAD').decode().split('\0'))
    config = json.loads((root/'.claude/content-review-policy.json').read_bytes())
    files = {}
    recovery_bases = {}
    requirements = {}
    recorded_events = []
    policy = None
    journal_names = [
        n for n in sorted(changed)
        if Path(n).parent == Path('reports/content-review-journals') and Path(n).suffix == '.jsonl'
    ]
    journal_rows = []
    fresh_job_ids = set()
    has_fresh_journal = False
    for name in journal_names:
        head_raw = git(root, 'show', 'HEAD:' + name)
        events = [json.loads(line) for line in head_raw.splitlines() if line]
        if not events:
            continue
        durable_raw = _durable_journal_bytes(root, name)
        is_restored_unchanged = durable_raw is not None and head_raw == durable_raw
        jid = _event_job_id(events)
        if not is_restored_unchanged:
            has_fresh_journal = True
            if jid:
                fresh_job_ids.add(jid)
        journal_rows.append((name, events, is_restored_unchanged, jid))
    for name, events, is_restored_unchanged, jid in journal_rows:
        if is_restored_unchanged and has_fresh_journal and (not jid or jid not in fresh_job_ids):
            continue
        last_event = events[-1]
        pending = last_event['kind'] in ('reserve', 'repair-pending')
        if pending:
            if 'thirdReviewClaimCategories' not in config or last_event['data']['number'] < 3:
                continue
            # Only the preceding reviewed round of this cycle can be eligible.
            prior = next((event for event in reversed(events[:-1]) if event['kind'] in ('record', 'begin', 'published')), None)
            if not prior or prior['kind'] != 'record' or prior['data']['number'] + 1 != last_event['data']['number']:
                continue
            last_event = prior
        if last_event['kind'] != 'record':
            continue
        last = last_event['data']
        if last.get('legacyImport'):
            continue
        recorded_events.append(last_event)
        if last['verdict']!='FAIL':
            continue
        maximum = last.get('maximumRounds',config['roundLimits'][last['profile']])
        if 'thirdReviewClaimCategories' in config and last['profile'] == 'high':
            if policy is None:
                import importlib.util
                spec = importlib.util.spec_from_file_location('release_review_budget', Path(__file__).with_name('content-review-policy.py'))
                policy = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(policy)
            report = json.loads(exact_file(root, last['report']).read_bytes())
            maximum = policy.recorded_limit(config, last['profile'], last_event['identity']['route'], report)
        if last['number'] < maximum:continue
        admit=json.loads(exact_file(root,last['admission']).read_bytes())
        snapshot=json.loads(exact_file(root,admit['snapshot']).read_bytes())
        if snapshot['manifest'].get('workflowKind')!='mindmap-pass' or not snapshot.get('correctionBoundary'):
            continue
        boundary_doc=json.loads(exact_file(root,snapshot['correctionBoundary']).read_bytes())
        boundary=boundary_doc['files']
        rec_base=boundary_doc.get('recoveryBaseCommit')
        route=admit['identity']['route'].rstrip('/')
        row=next(v for v in snapshot['manifest']['routes'] if v['path'].rstrip('/')==route)
        rendered_row=next(v for v in snapshot['routes'] if v['path'].rstrip('/')==route)
        canon=snapshot['manifest']['canonicalBase'].rstrip('/')
        for path in set(row.get('correctionContentFiles',[])) & changed:
            ref=boundary[path].get('artifact')
            if not ref:continue
            requirements.setdefault(path,[]).append({
                'canonicalBase': canon,
                'route': route,
                'fingerprint': rendered_row['fingerprint'],
                'textSha256': rendered_row.get('textSha256'),
                'semantic': rendered_row['semantic'],
                'ref': ref,
                'recoveryBaseCommit': rec_base,
            })
    if requirements:
        recorded_snapshots = []
        seen_snapshots = set()
        for event in recorded_events:
            admit_ref = event['data'].get('admission')
            if not admit_ref:
                continue
            try:
                admit = json.loads(exact_file(root, admit_ref).read_bytes())
                snap_ref = admit['snapshot']
                if snap_ref['sha256'] in seen_snapshots:
                    continue
                snapshot = json.loads(exact_file(root, snap_ref).read_bytes())
                if snapshot['manifest'].get('workflowKind') != 'mindmap-pass' or not snapshot.get('correctionBoundary'):
                    continue
                boundary_doc = json.loads(exact_file(root, snapshot['correctionBoundary']).read_bytes())
                boundary = boundary_doc['files']
                rec_base = boundary_doc.get('recoveryBaseCommit')
            except (ValueError, KeyError):
                continue
            seen_snapshots.add(snap_ref['sha256'])
            recorded_snapshots.append((snapshot, boundary, rec_base))
        for path, reqs in requirements.items():
            head_sha = hashlib.sha256(git(root, 'show', 'HEAD:' + path)).hexdigest()
            compatible = []
            for snap, bnd, rbase in recorded_snapshots:
                cand_ref = snapshot_preserves_all(snap, bnd, path, reqs)
                if cand_ref:
                    compatible.append((snap.get('capturedAt', ''), cand_ref, rbase))
            head_match = next(((ref, rbase) for _, ref, rbase in compatible if ref.get('sha256') == head_sha), None)
            if head_match is not None:
                files[path], recovery_bases[path] = head_match
            elif compatible:
                compatible.sort(key=lambda item: item[0])
                files[path], recovery_bases[path] = compatible[-1][1], compatible[-1][2]
            elif len({r['ref']['sha256'] for r in reqs}) == 1:
                files[path] = reqs[0]['ref']
                recovery_bases[path] = reqs[0].get('recoveryBaseCommit')
            else:
                raise ValueError('Two final reviews refer to conflicting candidate versions: ' + path)
    changes=[]
    for name, ref in files.items():
        expected=exact_file(root,ref).read_bytes()
        head_bytes=git(root,'show','HEAD:'+name)
        if head_bytes==expected:continue
        # Work only on this branch's own committed page source. Never replace
        # unstaged edits or unrelated files; integrate concurrent default-branch
        # changes only when a clean 3-way merge proves zero overlap on reviewed hunks.
        path=(root/name).resolve()
        if (not path.is_relative_to(root) or path.is_symlink() or not path.is_file()
            or path.read_bytes()!=head_bytes
            or git(root,'diff','--cached','--name-only','--',name).strip()):
            raise ValueError('Reconcile concurrent edits to '+name+' against the retained reviewed version')
        merge_base=_resolve_merge_base(root, recovery_bases.get(name), base)
        if not git(root,'diff','--name-only',merge_base,'origin/main','--',name).strip():
            changes.append((name,path,expected))
            continue
        integrated=_three_way_integrate_reviewed(root, name, expected, merge_base)
        if integrated is None:
            raise ValueError('Reconcile concurrent edits to '+name+' against the retained reviewed version')
        if head_bytes==integrated:
            continue
        changes.append((name,path,integrated))
    if changes and not dry_run:
        for _,path,raw in changes:path.write_bytes(raw)
        names=[entry[0] for entry in changes]
        git(root,'add','--',*names)
        git(root,'commit','--only','-qm','Restore exact page sources from the final independent review','--',*names)
    if not dry_run:
        import importlib.util
        archive_path=Path(__file__).with_name('review-archive.py')
        if archive_path.is_file() and (root/'.claude/tools/content-review-durable.py').is_file():
            spec=importlib.util.spec_from_file_location('prepush_review_archive',archive_path);archive=importlib.util.module_from_spec(spec);spec.loader.exec_module(archive)
            delta=git(root,'diff','--no-renames','--name-only','-z','origin/main','HEAD').decode().split('\0')
            archive.confirm_changed_journals(root,delta)
            if archive.search_job(root):archive.require_search_archive(root,delta)
            big_ts=[d for d in delta if d.startswith('reports/content-review-evidence/') and d.endswith('.ts') and (root/d).is_file() and (root/d).stat().st_size>2_000_000]
            if big_ts:
                git(root,'rm','-f','-q','--',*big_ts)
                git(root,'commit','--only','-qm','Omit archived >2MB .ts source blobs from main (retained on automation/content-review-journals)','--',*big_ts)
    return [entry[0] for entry in changes]


if __name__=='__main__':
    root=Path(subprocess.check_output(['git','rev-parse','--show-toplevel'],text=True).strip()).resolve()
    result=prepare(root,sys.argv[1],dry_run='--dry-run' in sys.argv[2:])
    if result:print('Final reviewed sources:',', '.join(result))

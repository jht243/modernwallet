"""Portable canonical handoffs using the verified native validators and snapshot logic."""
import argparse, copy, datetime, hashlib, importlib.util, json, os, re, uuid
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(Path(path).read_bytes())


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def inside(root, rel):
    path = (root / rel).resolve()
    require(root.resolve() in path.parents, 'Keep workflow artifacts inside the active repository')
    return path


def evidence_ref(root, ref):
    require(isinstance(ref, dict) and set(ref) >= {'path', 'sha256'}, 'Missing hash-bound artifact')
    path = inside(root, ref['path'])
    require(sha(path.read_bytes()) == ref['sha256'], 'Changed handoff evidence: ' + ref['path'])
    return path


def client_service_release_check(root, h, snapshot, renderer):
    """Owner two-attempt service release is separate from an editorial PASS."""
    release = read(evidence_ref(root, h['reviewRelease']))
    require(release.get('status') == 'client-review-release' and
            release.get('policy') == 'owner-client-correction-release-2026-11-05.1', 'unknown client-service release')
    contract = evidence_ref(root, release.get('policyContract'))
    require(contract == (root / '.claude/commands/_client-delivery-review.md').resolve() and
            'Client corrections — direct owner clarification, 2026-11-05' in contract.read_text(),
            'current owner client-correction policy required')
    rows = read(root / 'scripts/paid_placements/fix-queue.json')
    row = next((r for r in rows if h['jobId'] == 'service:' + str(r.get('id'))), None)
    require(row and row.get('kind') == 'factualCorrection' and row.get('serviceSla') and
            row.get('sourceMessageId') == release.get('sourceMessageId') and
            re.fullmatch(r'[a-f0-9]{16}', str(row.get('sourceMessageId', ''))) and
            row.get('threadId') and row.get('vendorEmail') and row.get('requestText'),
            'existing source-backed canonical client correction required')
    require(not any(row.get(k) for k in ('test', 'sourceHold', 'ownerReviewHold', 'customerReviewBeforePublish',
            'customerApprovalRequired', 'professionalReviewPending', 'optOut', 'suppression', 'cancelledAt')) and
            not (row.get('professionalReviewRequired') and row.get('professionalReviewStatus') not in ('approved', 'PASS')),
            'client-service release cannot override a protected dependency')
    require(release.get('dueAt') == row.get('dueAt') and h['reviewCounters']['reworks'] >= 2,
            'retain service deadline and actual capped rework history')
    refs = release.get('reviewHistory') or []
    require(len(refs) >= 2 and len({r.get('sha256') for r in refs}) == len(refs) and
            len(refs) == h['reviewCounters']['reviews'], 'retain actual independent review history')
    reports = [read(evidence_ref(root, ref)) for ref in refs]
    require(all(r.get('reviewer') and r.get('sourceMessageId') == row['sourceMessageId'] and
            r.get('verdict') in ('PASS', 'FAIL') for r in reports), 'actual source-specific independent verdicts required')
    latest = read(evidence_ref(root, h.get('review')))
    require(latest == reports[-1] and latest.get('verdict') == release.get('priorVerdictRetained'),
            'latest actual editorial verdict must remain honest')
    renderer.valid_snapshot(snapshot)
    paths = {r['path'] for r in snapshot['routes']}
    require(paths == set(h['routes']) == {r['path'] for r in latest['routes']} and
            release.get('latestCandidateSnapshotSha256') == snapshot['snapshotSha256'] and
            release.get('priorSnapshotSha256') == latest.get('snapshotSha256'), 'client service candidate/scope changed')
    required = {urlsplit(u).path.rstrip('/') for u in row.get('affectedPages', []) + [row.get('pageUrl', '')] if u}
    require(required <= paths, 'client service omitted an affected page')
    checks = release.get('latestCandidateChecks') or []
    require({r.get('path') for r in checks} == paths and len(checks) == len(paths) and
            all(r.get('status') == 200 and r.get('requiredText') and r.get('forbiddenTextAbsent') and
                r.get('unsupportedHumanReviewCreditAbsent') and
                r.get('fingerprint') == next(p['fingerprint'] for p in snapshot['routes'] if p['path'] == r['path'])
                for r in checks), 'retain exact mechanical/source/attribution checks for every released route')
    require(urlsplit(h['canonicalBase']).scheme == 'https' and h['canonicalBase'] == snapshot['manifest']['canonicalBase'],
            'service handoff must use its actual captured canonical origin')


def approved_link_audit_scope_check(root, h, old, phase):
    spec = importlib.util.spec_from_file_location('approved_link_audit_scope', Path(__file__).with_name('approved-link-audit-scope.py'))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    renderer_spec = importlib.util.spec_from_file_location('dependency_renderer', Path(__file__).with_name('rendered-audit.py'))
    renderer = importlib.util.module_from_spec(renderer_spec); renderer_spec.loader.exec_module(renderer)
    from types import SimpleNamespace
    module.check(root, h, old, phase, SimpleNamespace(require=require, read=read, evidence_ref=evidence_ref), renderer)


def preparation_scope_check(root, h, old, phase):
    """Reconcile researched targets before approval without resetting a job."""
    require(phase not in ['write', 'publish'], 'Route changes cannot begin writing or publication')
    for start in [h, old]:
        current = start
        while current:
            require(not any(current.get(k) for k in
                            ['publicationAuthority', 'phase0Approval', 'approval', 'reviewRelease', 'snapshot', 'review', 'reviewPairs']),
                    'Approved or reviewed route scope is locked')
            for ref in current.get('sources', []) + current.get('candidates', []):
                require(not re.search(r'phase[-_]?0[-_]approval', Path(ref['path']).name, re.I),
                        'Approval evidence locks route scope')
                if not ref['path'].endswith('.json'):
                    continue
                artifact = evidence_ref(root, ref)
                try:
                    record = read(artifact)
                except (json.JSONDecodeError, UnicodeDecodeError):
                    continue
                require(not (isinstance(record, dict) and record.get('jobId') == h['jobId'] and
                             any(record.get(k) for k in ['approvedManifest', 'approvalSource'])),
                        'Approval evidence locks route scope')
            current = read(evidence_ref(root, current['previous'])) if current.get('previous') else None
    receipt = read(evidence_ref(root, h.get('preparationScopeChange')))
    before, after = set(old['routes']), set(h['routes'])
    require(receipt.get('version') == 1 and receipt.get('kind') == 'preparation-route-reconciliation' and
            receipt.get('jobId') == h['jobId'] and receipt.get('previousHandoff') == h['previous'],
            'Scope reconciliation must bind this exact canonical history')
    require(set(receipt.get('fromRoutes', [])) == before and set(receipt.get('toRoutes', [])) == after,
            'Scope reconciliation routes do not match')
    expected = {(r, 'add') for r in after - before} | {(r, 'remove') for r in before - after}
    changes = receipt.get('changes', [])
    require(isinstance(changes, list) and all(isinstance(c, dict) for c in changes) and
            len(changes) == len(expected) and
            {(c.get('route'), c.get('action')) for c in changes} == expected,
            'Every route addition and removal needs an explicit reconciliation')
    for change in changes:
        require(isinstance(change.get('reason'), str) and len(change['reason'].strip()) >= 30 and
                isinstance(change.get('evidence'), list) and change['evidence'],
                'Route reconciliation needs a concrete reason and inspected evidence')
        for ref in change['evidence']:
            evidence_ref(root, ref)


def _same_site_origin(root, base_a, base_b):
    if base_a == base_b:
        return True
    ua, ub = urlsplit(str(base_a or '')), urlsplit(str(base_b or ''))
    if ua.scheme != 'https' or ub.scheme != 'https' or not ua.hostname or not ub.hostname:
        return False
    ha, hb = ua.hostname.lower().rstrip('.'), ub.hostname.lower().rstrip('.')
    if ha.removeprefix('www.') != hb.removeprefix('www.'):
        return False
    crp_path = Path(root) / '.claude/content-review-policy.json'
    if crp_path.is_file():
        hosts = {str(h).strip().lower().rstrip('.') for h in (read(crp_path).get('canonicalHosts') or []) if h}
        if hosts:
            return ha in hosts and hb in hosts
    return True


def _norm_route_set(routes):
    return {(str(r).rstrip('/') or '/') for r in (routes or []) if str(r or '').strip()}


def _is_exact_local_route(value):
    """Return True iff value is a single exact local route path without fused notes or extra routes."""
    if not isinstance(value, str):
        return False
    s = value.strip()
    if not s.startswith('/') or s.startswith('//') or ' /' in s:
        return False
    path = s.split('#', 1)[0].split('?', 1)[0]
    return bool(path) and not re.search(r'[\s,;()\[\]{}<>"\']', path)


def handoff_check(root, path, actor=None, phase=None, visited=None):
    visited = set() if visited is None else set(visited)
    key = str(path.resolve())
    require(key not in visited, 'Circular handoff history')
    visited.add(key)
    h = read(path)
    origin = urlsplit(h.get('canonicalBase', ''))
    require(h.get('version') == 1 and h.get('siteId') == read(root / '.claude/content-review-policy.json')['siteId'],
            'Handoff belongs to another site or protocol')
    require(origin.scheme == 'https' and origin.hostname and not origin.username and not origin.password
            and origin.port in (None, 443) and not origin.path.strip('/') and not origin.query and not origin.fragment,
            'Use the actual canonical HTTPS origin')
    for name in ['jobId', 'producer', 'nextAction']:
        require(isinstance(h.get(name), str) and h[name].strip(), 'Missing handoff ' + name)
    require(h.get('routes') and len(h['routes']) == len(set(h['routes'])), 'Missing or duplicate handoff routes')
    require(all(_is_exact_local_route(r) for r in h['routes'] if isinstance(r, str) and r.strip().startswith('/')),
            'Handoff routes must be exact single local routes')
    require(h.get('candidates'), 'Handoff must identify the current candidate or preparation artifacts')
    for ref in h['candidates']:
        candidate_path = evidence_ref(root, ref)
        if candidate_path.suffix == '.json':
            try:
                candidate = read(candidate_path)
            except (ValueError, UnicodeError):
                candidate = None
            if isinstance(candidate, dict) and candidate.get('scopeContinuation'):
                continuation_spec = importlib.util.spec_from_file_location(
                    'handoff_scope_continuation', root / '.claude/tools/mindmap-scope-continuation.py')
                continuation = importlib.util.module_from_spec(continuation_spec)
                continuation_spec.loader.exec_module(continuation)
                continuation.validate(root, candidate)
    require(isinstance(h.get('sources'), list) and isinstance(h.get('findings'), list), 'Missing source/finding ledger')
    for source in h['sources']:
        evidence_ref(root, source)
        for field in ['checkedAt', 'refreshWhen', 'scope']:
            require(isinstance(source.get(field), str) and len(source[field].strip()) >= 8, 'Missing source freshness/scope')
    counters = h.get('reviewCounters', {})
    require(set(counters) == {'reviews', 'reworks'} and all(type(v) is int and v >= 0 for v in counters.values()),
            'Preserve the actual review/rework counters')
    ids = [f.get('id') for f in h['findings']]
    require(all(ids) and len(ids) == len(set(ids)), 'Findings need unique stable identities')
    for finding in h['findings']:
        require(finding.get('status') in ['open', 'resolved'] and len(finding.get('evidence', '').strip()) >= 30,
                'Findings must preserve status and concrete evidence')
    if h.get('previous'):
        old = handoff_check(root, evidence_ref(root, h['previous']), visited=visited)
        require(h['jobId'] == old['jobId'] and _same_site_origin(root, h['canonicalBase'], old['canonicalBase']),
                'Canonical job identity changed')
        old_norm = _norm_route_set(old['routes'])
        cur_norm = _norm_route_set(h['routes'])
        if cur_norm != old_norm:
            is_subbatch_narrowing = bool(cur_norm and cur_norm < old_norm and not h.get('preparationScopeChange'))
            is_multibatch_publish = bool(phase == 'publish' and 'reviewPairs' in h and old_norm <= cur_norm and not h.get('preparationScopeChange'))
            if h.get('approvedLinkDependencies'):
                approved_link_audit_scope_check(root, h, old, phase)
            elif not (is_subbatch_narrowing or is_multibatch_publish):
                preparation_scope_check(root, h, old, phase)
        require(all(counters[k] >= old['reviewCounters'][k] for k in counters), 'Review counters cannot reset')
        require({f['id'] for f in old['findings']} <= set(ids), 'Prior findings cannot disappear')
    if phase == 'audit':
        require(actor != h['producer'], 'Independent reviewer cannot review their own handoff')
    if phase == 'publish':
        spec = importlib.util.spec_from_file_location('handoff_renderer', root / '.claude/tools/rendered-audit.py')
        renderer = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(renderer)
        if 'reviewPairs' in h:
            pairs = h['reviewPairs']
            require(isinstance(pairs, list) and pairs and
                    not any(h.get(k) for k in ('reviewRelease', 'snapshot', 'review')),
                    'Use a single editorial release authority for each route')
            covered = set()
            for pair in pairs:
                snap = read(evidence_ref(root, pair.get('snapshot')))
                report = read(evidence_ref(root, pair.get('review')))
                manifest = snap.get('manifest', {})
                m_job = str(manifest.get('jobId') or '').strip()
                r_job = str(report.get('jobId', m_job) or '').strip()
                h_job = str(h.get('jobId') or '').strip()
                same_job = bool(h_job) and (m_job == h_job or m_job.startswith(h_job + '-cont-')) and (r_job == h_job or r_job.startswith(h_job + '-cont-'))
                require(manifest.get('workflowKind') == 'mindmap-pass' and
                        same_job and
                        _same_site_origin(root, manifest.get('canonicalBase', ''), h['canonicalBase']),
                        'Each editorial approval must belong to this exact job and site')
                renderer.review_check(snap, report)
                pair_routes = [row['path'] for row in snap['routes']]
                require(pair_routes and len(pair_routes) == len(set(pair_routes)) and covered.isdisjoint(pair_routes),
                        'Each approved route must appear exactly once')
                covered.update(pair_routes)
            require(_norm_route_set(covered) == _norm_route_set(h['routes']), 'Editorial approvals must cover the complete handoff')
            return h
        snapshot = read(evidence_ref(root, h.get('snapshot')))
        if h.get('reviewRelease'):
            release = read(evidence_ref(root, h['reviewRelease']))
            if release.get('kind') == 'source-approved-capped-paid-resume-v1':
                spec = importlib.util.spec_from_file_location('approved_paid_draft_release',
                                                              root / 'scripts/paid_placements/approved_draft_release.py')
                paid_resume = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(paid_resume)
                paid_resume.publish_check(root, h, snapshot, renderer)
            else:
                client_service_release_check(root, h, snapshot, renderer)
        else:
            renderer.review_check(snapshot, read(evidence_ref(root, h.get('review'))))
    return h


def exclusive(path, raw, local):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as stream:
        stream.write(raw)
    local.require(path.read_bytes() == raw, 'Artifact write did not preserve exact bytes')


def snapshot(root, path, directory, local, expected=None):
    raw = path.read_bytes()
    digest = local.sha(raw)
    local.require(expected is None or digest == expected, 'Changed input; never rebind a stale evidence hash: ' + str(path))
    target = directory / 'blobs' / digest / path.name
    if target.exists():
        local.require(target.read_bytes() == raw, 'Immutable snapshot was changed')
    else:
        try:
            exclusive(target, raw, local)
        except FileExistsError:
            local.require(target.read_bytes() == raw, 'Concurrent snapshot collision')
    return {'path': str(target.resolve().relative_to(root.resolve())), 'sha256': digest,
            'originPath': str(path.resolve().relative_to(root.resolve()))}


def write_json(path, value, local):
    exclusive(path, (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode(), local)


def seal(root, draft, out, local, actor=None, phase=None):
    local.require(not out.exists() and draft != out, 'Handoffs are immutable; use a new output path')
    local.handoff_check(root, draft, actor=actor, phase=phase)
    value = copy.deepcopy(local.read(draft))
    for collection in ('candidates', 'sources'):
        value[collection] = [{**ref, **snapshot(root, local.evidence_ref(root, ref), out.parent, local, ref['sha256']),
                              'originPath': ref.get('originPath', ref['path'])}
                             for ref in value[collection]]
    if 'reviewPairs' in value:
        for pair in value['reviewPairs']:
            for field in ('snapshot', 'review'):
                ref = pair[field]
                pair[field] = {**ref, **snapshot(root, local.evidence_ref(root, ref), out.parent,
                                                  local, ref['sha256']),
                               'originPath': ref.get('originPath', ref['path'])}
    for field in ('previous', 'snapshot', 'review', 'reviewRelease'):
        if value.get(field):
            ref = value[field]
            value[field] = {**ref, **snapshot(root, local.evidence_ref(root, ref), out.parent, local, ref['sha256']),
                            'originPath': ref.get('originPath', ref['path'])}
    pending = out.with_name(out.name + '.pending-' + uuid.uuid4().hex)
    try:
        write_json(pending, value, local)
        local.handoff_check(root, pending, actor=actor, phase=phase)
        os.link(pending, out)
    finally:
        if pending.exists():
            pending.unlink()
    return value


def reconcile_findings(root, current, authority, out, local):
    """Apply only an independent review's explicit resolutions; grants no approval."""
    local.require(current != out and not out.exists(), 'Keep the current handoff immutable; choose a new output')
    raw = current.read_bytes()
    local.handoff_check(root, current)
    local.require(current.read_bytes() == raw, 'Handoff changed during reconciliation')
    value = copy.deepcopy(json.loads(raw))
    review_raw = authority.read_bytes()
    review = json.loads(review_raw)
    local.require(isinstance(review, dict), 'Resolution authority must be a review object')
    local.require(review.get('verdict') == 'PASS' and isinstance(review.get('reviewer'), str)
                  and review['reviewer'].strip() and review['reviewer'] != value['producer'],
                  'Actual independent PASS authority is required; producer cannot resolve its own findings')
    local.require(review.get('jobId') == value['jobId'], 'Resolution authority belongs to another canonical job')
    matched = []
    for candidate_ref in value['candidates']:
        try:
            candidate = local.read(local.evidence_ref(root, candidate_ref))
        except (ValueError, UnicodeError):
            continue
        if (isinstance(candidate, dict) and isinstance(candidate.get('actions'), list)
                and isinstance(candidate.get('preparation'), dict)
                and local.object_sha(candidate) == review.get('manifestSha256')):
            matched.append(candidate)
    local.require(bool(matched), 'Resolution authority must bind the exact current canonical preparation manifest')
    local.require(matched[0].get('jobId') in (None, value['jobId']), 'Preparation manifest belongs to another job')
    local.require(review['reviewer'] != matched[0].get('author'), 'Manifest author cannot resolve its own findings')
    ids = review.get('resolvedFindingIds')
    local.require(isinstance(ids, list) and ids and all(isinstance(i, str) and i for i in ids)
                  and len(ids) == len(set(ids)), 'Review must explicitly list unique resolved finding IDs; PASS alone resolves nothing')
    known = {finding['id'] for finding in value['findings']}
    local.require(set(ids) <= known, 'Resolution authority names unknown findings')
    review_findings = review.get('findings', [])
    local.require(isinstance(review_findings, list) and all(isinstance(f, dict) for f in review_findings),
                  'Review findings must be a list of objects')
    for finding in review_findings:
        if finding.get('id') in ids:
            local.require(finding.get('status') == 'resolved', 'Review declares a contradictory finding status')
    ref = snapshot(root, authority, out.parent, local, local.sha(review_raw))
    previous = snapshot(root, current, out.parent, local, local.sha(raw))
    value['previous'] = previous
    value['sources'].append({**ref, 'checkedAt': datetime.datetime.now(datetime.timezone.utc).isoformat(),
                             'refreshWhen': 'If the independently reviewed candidate changes',
                             'scope': 'Independent preparation review and explicit finding resolutions'})
    for finding in value['findings']:
        if finding['id'] in ids:
            finding['status'] = 'resolved'
            finding['resolutionAuthority'] = ref
            finding['evidence'] += ' | Resolved by independent review: ' + ref['path'] + ' (' + ref['sha256'] + ')'
    pending = out.with_name(out.name + '.resolution-draft-' + uuid.uuid4().hex)
    try:
        write_json(pending, value, local)
        seal(root, pending, out, local)
    finally:
        if pending.exists():
            pending.unlink()
    return {'handoff': str(out.relative_to(root)), 'resolvedFindingIds': ids,
            'approval': 'none; synchronized explicit independent review metadata only'}


def api():
    return SimpleNamespace(
        require=require,
        read=read,
        sha=sha,
        inside=inside,
        evidence_ref=evidence_ref,
        handoff_check=handoff_check,
        object_sha=lambda value: sha(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()),
    )


def focused(root, path, stage, actor=None):
    h = handoff_check(root, path, actor=actor, phase=stage)
    return {k: v for k, v in h.items() if k not in ('previous', 'findings')} | {
        'findings': [f for f in h['findings'] if f['status'] == 'open'],
        'resolvedFindingIds': [f['id'] for f in h['findings'] if f['status'] == 'resolved'],
        'handoff': {'path': str(path.resolve().relative_to(root.resolve())), 'sha256': sha(path.read_bytes())},
    }


def _load_renderer_helper(root):
    renderer_path = root / '.claude/tools/rendered-audit.py'
    if not renderer_path.is_file():
        return None
    spec_r = importlib.util.spec_from_file_location('handoff_canonical_probe', renderer_path)
    mod_r = importlib.util.module_from_spec(spec_r)
    spec_r.loader.exec_module(mod_r)
    return mod_r


def _resolve_site_origin(root, snapshot_obj=None, previous_obj=None, is_layer3_local=False):
    site_id = None
    crp_path = root / '.claude/content-review-policy.json'
    crp_cfg = read(crp_path) if crp_path.is_file() else {}
    if isinstance(crp_cfg.get('siteId'), str) and crp_cfg['siteId'].strip():
        site_id = crp_cfg['siteId'].strip()
    if is_layer3_local and previous_obj and previous_obj.get('canonicalBase'):
        return site_id, previous_obj['canonicalBase']
    if snapshot_obj and isinstance(snapshot_obj.get('manifest'), dict):
        snap_base = snapshot_obj['manifest'].get('canonicalBase')
        if isinstance(snap_base, str) and snap_base.startswith('https://'):
            return site_id, snap_base
    mod_r = _load_renderer_helper(root)
    if mod_r is not None and hasattr(mod_r, 'detect_rendered_canonical_base'):
        detected = mod_r.detect_rendered_canonical_base(root)
        if isinstance(detected, str) and detected.startswith('https://'):
            return site_id, detected
    if previous_obj and previous_obj.get('canonicalBase'):
        return site_id, previous_obj['canonicalBase']
    local_path = root / '.claude/workflow-policy.local.json'
    if local_path.is_file():
        local_cfg = read(local_path)
        if isinstance(local_cfg.get('canonicalBase'), str) and local_cfg['canonicalBase'].startswith('https://'):
            return site_id, local_cfg['canonicalBase']
    hosts = crp_cfg.get('canonicalHosts') or []
    if hosts:
        non_www = [h for h in hosts if isinstance(h, str) and not h.startswith('www.')]
        chosen = non_www[0] if non_www else hosts[0]
        return site_id, 'https://' + chosen
    raise ValueError('Cannot determine canonicalBase; configure .claude/content-review-policy.json canonicalHosts')


def _extract_routes(manifest_obj, snapshot_obj=None, explicit_routes=(), root=None):
    if explicit_routes:
        routes = [r.strip() for r in explicit_routes if r and r.strip()]
    else:
        routes = []
        for act in manifest_obj.get('actions', []):
            if not isinstance(act, dict) or act.get('bucket') == 'consolidation advisory':
                continue
            target = str(act.get('target') or '').strip()
            if target.startswith('/'):
                require(_is_exact_local_route(target), 'Manifest action target must be a single exact local route: ' + target)
                clean_route = target.split('#', 1)[0].split('?', 1)[0]
                if clean_route:
                    routes.append(clean_route)
        for brief in manifest_obj.get('newPageBriefs', []):
            if isinstance(brief, dict):
                target = str(brief.get('target') or '').strip()
                if target.startswith('/'):
                    require(_is_exact_local_route(target), 'Manifest brief target must be a single exact local route: ' + target)
                    routes.append(target.split('#', 1)[0].split('?', 1)[0])
                links = brief.get('links')
                if isinstance(links, dict):
                    for l_item in (links.get('inbound') or []):
                        if isinstance(l_item, dict):
                            src = str(l_item.get('source') or '').strip()
                            if src.startswith('/'):
                                require(_is_exact_local_route(src), 'Inbound link source must be a single exact local route: ' + src)
                                clean_src = src.split('#', 1)[0].split('?', 1)[0]
                                if clean_src:
                                    routes.append(clean_src)
                inbound = brief.get('inboundLinks')
                if isinstance(inbound, dict):
                    for l_item in (inbound.get('placements') or []):
                        if isinstance(l_item, dict):
                            src = str(l_item.get('source') or '').strip()
                            if src.startswith('/'):
                                require(_is_exact_local_route(src), 'Inbound link source must be a single exact local route: ' + src)
                                clean_src = src.split('#', 1)[0].split('?', 1)[0]
                                if clean_src:
                                    routes.append(clean_src)
        if not routes and snapshot_obj and isinstance(snapshot_obj.get('routes'), list):
            for r in snapshot_obj['routes']:
                if isinstance(r, dict) and str(r.get('path') or '').startswith('/'):
                    routes.append(r['path'])
    if root is not None:
        mod_r = _load_renderer_helper(root)
        if mod_r is not None and hasattr(mod_r, 'normalize_site_route'):
            snap_by_norm = {}
            if snapshot_obj and isinstance(snapshot_obj.get('routes'), list):
                for r in snapshot_obj['routes']:
                    if isinstance(r, dict) and str(r.get('path') or '').startswith('/'):
                        p = r['path']
                        snap_by_norm[p.rstrip('/') or '/'] = p
            routes = [snap_by_norm.get(r.rstrip('/') or '/', mod_r.normalize_site_route(root, r)) for r in routes]
    deduped = list(dict.fromkeys(routes))
    require(bool(deduped), 'No route paths starting with "/" found in approval manifest; pass --route /actual-route explicitly')
    return deduped


def _active_write_instructions(root, manifest_obj, active_routes=()):
    route_norms = {(str(r).rstrip('/') or '/') for r in (active_routes or ()) if r}
    has_new = bool(manifest_obj.get('newPageBriefs'))
    has_tool = False
    has_meta = False
    has_body = False
    has_links = False
    for act in (manifest_obj.get('actions') or []):
        if not isinstance(act, dict):
            continue
        tgt = str(act.get('target') or '').split('#', 1)[0].split('?', 1)[0].strip()
        if route_norms and tgt.startswith('/') and (tgt.rstrip('/') or '/') not in route_norms:
            continue
        b = str(act.get('bucket') or '').strip().lower()
        fmt = (str(act.get('format') or '') + ' ' + str(act.get('medium') or '')).lower()
        if b == 'create new content':
            has_new = True
        elif b == 'update existing metadata':
            has_meta = True
        elif b == 'update existing body text':
            has_body = True
        elif b == 'add internal links':
            has_links = True
        if any(k in fmt for k in ('tool', 'calculator', 'interactive', 'simulator')):
            has_tool = True
    for brief in (manifest_obj.get('newPageBriefs') or []) + (manifest_obj.get('scopeBriefs') or []):
        if not isinstance(brief, dict):
            continue
        tgt = str(brief.get('target') or '').split('#', 1)[0].split('?', 1)[0].strip()
        if route_norms and tgt.startswith('/') and (tgt.rstrip('/') or '/') not in route_norms:
            continue
        ident = brief.get('identity') or {}
        pres = brief.get('presentation') or {}
        fmt = ' '.join(str(x or '') for x in (ident.get('format'), ident.get('medium'), pres.get('medium'))).lower()
        if any(k in fmt for k in ('tool', 'calculator', 'interactive', 'simulator')):
            has_tool = True
        links = brief.get('links') or {}
        inbound = brief.get('inboundLinks') or {}
        for item in list(links.get('inbound') or []) + list(inbound.get('placements') or []):
            if not isinstance(item, dict):
                continue
            src = str(item.get('source') or '').split('#', 1)[0].split('?', 1)[0].strip()
            if not route_norms or (src.startswith('/') and (src.rstrip('/') or '/') in route_norms):
                has_links = True
    chosen = []
    if has_meta and (root / '.claude/commands/mindmap-pass/phase-2-metadata.md').is_file():
        chosen.append('.claude/commands/mindmap-pass/phase-2-metadata.md')
    if has_new:
        chosen.append('.claude/commands/mindmap-pass/phase-3-new-content.md')
    if has_tool and (root / '.claude/commands/mindmap-pass/phase-3c-tool-build.md').is_file():
        chosen.append('.claude/commands/mindmap-pass/phase-3c-tool-build.md')
    if has_body and (root / '.claude/commands/mindmap-pass/phase-5-body.md').is_file():
        chosen.append('.claude/commands/mindmap-pass/phase-5-body.md')
    if has_links:
        chosen.append('.claude/commands/mindmap-pass/phase-6-internal-linking.md')
    if not chosen:
        chosen = [
            '.claude/commands/mindmap-pass/phase-3-new-content.md',
            '.claude/commands/mindmap-pass/phase-6-internal-linking.md',
        ]
    return ' '.join(f'--instruction {rel}' for rel in chosen)


def _parse_review_pair_arg(root, pair_arg):
    if isinstance(pair_arg, (tuple, list)) and len(pair_arg) == 2:
        return Path(pair_arg[0]).resolve(), Path(pair_arg[1]).resolve()
    raw = str(pair_arg or '').strip()
    require(':' in raw, 'Pass --review-pair as <SNAPSHOT_JSON>:<REVIEW_JSON>: ' + raw)
    left, right = raw.split(':', 1)
    return inside(root, left.strip()), inside(root, right.strip())


def _project_routes_with_admission_snapshots(root, crp_mod, snapshot_path, review_path, target_routes, out_dir, prefix='projected-pair'):
    """Project `target_routes` from `(snapshot_path, review_path)` while honoring each route's
    exact `reviewBudget` admission `snapshot` path (including `repair-pending` blob paths)."""
    root = Path(root).resolve()
    snap_path = Path(snapshot_path).resolve()
    rev_path = Path(review_path).resolve()
    snap_obj = read(snap_path)
    rev_obj = read(rev_path)
    snap_sha = crp_mod.sha(snap_path.read_bytes())
    snap_route_paths = [r['path'] for r in (snap_obj.get('routes') or []) if isinstance(r, dict) and r.get('path')]
    rev_by_norm = {
        (str(r.get('path') or '').rstrip('/') or '/'): r
        for r in (rev_obj.get('routes') or [])
        if isinstance(r, dict) and r.get('path')
    }
    wanted_norms = [(str(r).rstrip('/') or '/') for r in target_routes if str(r or '').strip()]
    groups = []
    group_map = {}
    for w_norm in dict.fromkeys(wanted_norms):
        rr = rev_by_norm.get(w_norm)
        if not rr:
            continue
        actual_route = rr['path']
        src_snap = snap_path
        adm_ref = rr.get('reviewBudget')
        if isinstance(adm_ref, dict) and adm_ref.get('path'):
            try:
                adm = read(crp_mod.artifact(root, adm_ref))
                adm_snap = adm.get('snapshot') or {}
                if adm_snap.get('sha256') == snap_sha and adm_snap.get('path'):
                    cand_snap = (root / adm_snap['path']).resolve()
                    if cand_snap.is_file() and root in cand_snap.parents and crp_mod.sha(cand_snap.read_bytes()) == snap_sha:
                        src_snap = cand_snap
            except Exception:
                pass
        key = str(src_snap)
        if key not in group_map:
            group_map[key] = (src_snap, [])
            groups.append(key)
        group_map[key][1].append(actual_route)

    out_dir = Path(out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for g_idx, key in enumerate(groups, 1):
        src_snap, g_routes = group_map[key]
        # Fast-path when already exact single-source match with no approvalProjection needed
        src_rel = str(src_snap.relative_to(root))
        if (
            not rev_obj.get('approvalProjection')
            and set(g_routes) == set(snap_route_paths)
            and len(rev_by_norm) == len(g_routes)
            and all(
                not isinstance((rev_by_norm[(r.rstrip('/') or '/')].get('reviewBudget') or {}), dict)
                or str(((read(crp_mod.artifact(root, rev_by_norm[(r.rstrip('/') or '/')]['reviewBudget'])).get('snapshot') or {}).get('path') or src_rel)) == src_rel
                for r in g_routes
            )
        ):
            results.append((src_snap, rev_path, g_routes))
            continue
        base_tag = prefix if len(groups) == 1 else f'{prefix}-g{g_idx}'
        suffix = ''
        v_num = 1
        while (out_dir / f'{base_tag}-snapshot{suffix}.json').exists() or (out_dir / f'{base_tag}-review{suffix}.json').exists():
            v_num += 1
            suffix = f'-v{v_num}'
        ls_out = out_dir / f'{base_tag}-snapshot{suffix}.json'
        lr_out = out_dir / f'{base_tag}-review{suffix}.json'
        crp_mod.project(root, src_snap, rev_path, g_routes, ls_out, lr_out)
        results.append((ls_out, lr_out, g_routes))
    return results


def _index_snapshots_by_sha(snapshot_path, sources_by_path, manifest_path):
    """Map snapshotSha256 -> Path across passed snapshot, traced sources, and sibling audit* snapshots."""
    snap_by_sha = {}
    snap_cands = [Path(snapshot_path).resolve()]
    for p in (sources_by_path or {}).keys():
        if 'snapshot' in Path(p).name.lower():
            snap_cands.append(Path(p).resolve())
    for pat in ('audit*/*snapshot*.json', '*snapshot*.json'):
        snap_cands.extend(sorted(manifest_path.parent.glob(pat)))
    for sc in snap_cands:
        if sc.is_file():
            try:
                s_loaded = read(sc)
                if isinstance(s_loaded, dict) and s_loaded.get('snapshotSha256'):
                    snap_by_sha.setdefault(s_loaded['snapshotSha256'], sc.resolve())
            except Exception:
                pass
    return snap_by_sha


def _auto_resolve_publish_pairs(root, manifest_path, out_path, resolved_job, routes, snapshot_path, review_path, parsed_pairs, sources_by_path):
    """Automatically project partial/multi-round/repair-pending snapshots & reviews for `--phase publish`."""
    crp_path = root / '.claude/tools/content-review-policy.py'
    if not ((root / '.claude/content-review-policy.json').is_file() and crp_path.is_file()):
        return snapshot_path, review_path, parsed_pairs
    spec_crp = importlib.util.spec_from_file_location('handoff_publish_crp', crp_path)
    crp_mod = importlib.util.module_from_spec(spec_crp)
    spec_crp.loader.exec_module(crp_mod)
    proj_dir = out_path.parent.resolve() / 'auto-publish-pairs'

    if parsed_pairs:
        resolved = []
        for idx, (sp, rp) in enumerate(parsed_pairs, 1):
            r_doc = read(rp)
            if r_doc.get('approvalProjection'):
                resolved.append((sp, rp))
                continue
            r_routes = [r['path'] for r in (r_doc.get('routes') or []) if isinstance(r, dict) and r.get('path')]
            for p_snap, p_rev, _ in _project_routes_with_admission_snapshots(root, crp_mod, sp, rp, r_routes, proj_dir, f'pair-{idx}'):
                resolved.append((p_snap, p_rev))
        return None, None, resolved

    if not (snapshot_path and review_path):
        return snapshot_path, review_path, parsed_pairs

    s_doc = read(snapshot_path)
    r_doc = read(review_path)
    if r_doc.get('approvalProjection'):
        return snapshot_path, review_path, parsed_pairs

    snap_norms = {(r['path'].rstrip('/') or '/') for r in (s_doc.get('routes') or []) if isinstance(r, dict) and r.get('path')}
    rev_routes = [r['path'] for r in (r_doc.get('routes') or []) if isinstance(r, dict) and r.get('path')]
    rev_norms = {(r.rstrip('/') or '/') for r in rev_routes}
    handoff_norms = {(r.rstrip('/') or '/') for r in routes}
    missing_norms = handoff_norms - rev_norms
    extra_rev_norms = rev_norms - handoff_norms

    # Check if single snapshot+review has a pruned-subset mismatch, SHA mismatch vs review, or repair-pending admission mismatch
    needs_pair_projection = bool(missing_norms or extra_rev_norms or rev_norms != snap_norms or s_doc.get('snapshotSha256') != r_doc.get('snapshotSha256'))
    if not needs_pair_projection:
        snap_rel = str(Path(snapshot_path).resolve().relative_to(root.resolve()))
        for rr in (r_doc.get('routes') or []):
            adm_ref = rr.get('reviewBudget') if isinstance(rr, dict) else None
            if isinstance(adm_ref, dict) and adm_ref.get('path'):
                try:
                    adm = read(crp_mod.artifact(root, adm_ref))
                    if ((adm.get('snapshot') or {}).get('path') or snap_rel) != snap_rel:
                        needs_pair_projection = True
                        break
                except Exception:
                    pass
    if not needs_pair_projection:
        return snapshot_path, review_path, parsed_pairs

    snap_by_sha = _index_snapshots_by_sha(snapshot_path, sources_by_path, manifest_path)
    latest_snap_src = snap_by_sha.get(r_doc.get('snapshotSha256'), Path(snapshot_path).resolve())
    keep_latest_routes = [r for r in rev_routes if (r.rstrip('/') or '/') in handoff_norms]

    built_pairs = []
    if keep_latest_routes:
        for p_snap, p_rev, _ in _project_routes_with_admission_snapshots(root, crp_mod, latest_snap_src, review_path, keep_latest_routes, proj_dir, 'latest'):
            built_pairs.append((p_snap, p_rev))

    if missing_norms:
        cand_reviews = []
        seen_revs = {str(Path(review_path).resolve())}
        search_files = [Path(p) for p in sources_by_path.keys()]
        for pat in ('audit*/review*.json', 'review*.json'):
            search_files.extend(sorted(manifest_path.parent.glob(pat)))
        for cand_r in search_files:
            rp_abs = cand_r.resolve()
            if str(rp_abs) in seen_revs or not rp_abs.is_file():
                continue
            seen_revs.add(str(rp_abs))
            try:
                cdoc = read(rp_abs)
            except Exception:
                continue
            if not isinstance(cdoc, dict) or cdoc.get('approvalProjection') or not isinstance(cdoc.get('routes'), list):
                continue
            c_job = str(cdoc.get('jobId') or resolved_job).strip()
            if resolved_job and c_job and not (c_job == resolved_job or c_job.startswith(resolved_job + '-cont-')):
                continue
            cand_reviews.append((rp_abs, cdoc))

        for p_idx, (rp_abs, cdoc) in enumerate(cand_reviews, 1):
            if not missing_norms:
                break
            matched_routes = []
            src_snap_guess = snap_by_sha.get(cdoc.get('snapshotSha256'))
            for rr in cdoc.get('routes', []):
                if not isinstance(rr, dict) or not rr.get('path'):
                    continue
                rn = rr['path'].rstrip('/') or '/'
                if rn not in missing_norms:
                    continue
                if rr.get('verdict') != 'PASS' and not crp_mod.capped_release(root, s_doc):
                    continue
                if src_snap_guess is None and isinstance(rr.get('reviewBudget'), dict):
                    try:
                        adm = read(crp_mod.artifact(root, rr['reviewBudget']))
                        adm_sp = (adm.get('snapshot') or {}).get('path')
                        if adm_sp and (root / adm_sp).is_file():
                            src_snap_guess = (root / adm_sp).resolve()
                    except Exception:
                        pass
                matched_routes.append(rr['path'])
            if matched_routes and src_snap_guess is not None and src_snap_guess.is_file():
                try:
                    projected_groups = _project_routes_with_admission_snapshots(
                        root, crp_mod, src_snap_guess, rp_abs, matched_routes, proj_dir, f'prior-{p_idx}'
                    )
                    for p_snap, p_rev, g_routes in projected_groups:
                        built_pairs.append((p_snap, p_rev))
                        for gr in g_routes:
                            missing_norms.discard(gr.rstrip('/') or '/')
                except Exception:
                    continue

    if not missing_norms and (len(built_pairs) > 1 or built_pairs[0] != (Path(snapshot_path).resolve(), Path(review_path).resolve())):
        if len(built_pairs) == 1 and _norm_route_set([r['path'] for r in read(built_pairs[0][0])['routes']]) == handoff_norms:
            return built_pairs[0][0], built_pairs[0][1], ()
        return None, None, built_pairs
    return snapshot_path, review_path, parsed_pairs


def auto_seal(root, phase, manifest_path, producer, out_path, job_id=None, previous_path=None,
              snapshot_path=None, review_path=None, chart_review_path=None, readiness_path=None,
              extra_candidates=(), extra_sources=(), explicit_routes=(), next_action=None,
              actor=None, pack_out=None, rework=False, review_pairs=(), batch_handoffs=(),
              run_id=None):
    """Build, validate, and seal a canonical stage handoff (plus optional focused packet) in 1 command."""
    require(not out_path.exists(), 'Handoffs are immutable; use a new output path: ' + str(out_path))
    manifest_obj = read(manifest_path)
    prev_obj = read(previous_path) if previous_path else None
    snap_obj = read(snapshot_path) if snapshot_path else None
    rev_obj = read(review_path) if review_path else None
    parsed_pairs = [_parse_review_pair_arg(root, p) for p in (review_pairs or ())]
    if parsed_pairs:
        require(phase == 'publish' and not snapshot_path and not review_path,
                '--review-pair is only for --phase publish and replaces single --snapshot/--review')
        snap_obj = read(parsed_pairs[0][0])

    is_layer3_local = False
    local_cfg_path = root / '.claude/workflow-policy.local.json'
    if local_cfg_path.is_file() and (root / '.claude/tools/workflow-dispatch.local.py').is_file():
        try:
            is_layer3_local = read(local_cfg_path).get('site') == 'layer3labs'
        except ValueError:
            is_layer3_local = False

    site_id, canonical_base = _resolve_site_origin(root, snap_obj, prev_obj, is_layer3_local=is_layer3_local)
    resolved_job = (job_id or (prev_obj or {}).get('jobId') or manifest_obj.get('jobId') or '').strip()
    require(bool(resolved_job), 'Missing jobId in approval-manifest.json; pass --job-id explicitly')
    require(isinstance(producer, str) and producer.strip(), 'Provide a non-empty --producer identity')

    if parsed_pairs and not explicit_routes:
        pair_routes = []
        for sp, _ in parsed_pairs:
            for sr in read(sp).get('routes', []):
                if isinstance(sr, dict) and str(sr.get('path') or '').startswith('/'):
                    pair_routes.append(sr['path'])
        routes = list(dict.fromkeys(pair_routes))
        require(bool(routes), 'No routes found in --review-pair snapshots')
    elif prev_obj and not explicit_routes:
        routes = list(prev_obj['routes'])
        if not is_layer3_local:
            snap_by_norm = {}
            snap_sources = [read(sp) for sp, _ in parsed_pairs] if parsed_pairs else ([snap_obj] if snap_obj else [])
            for s_item in snap_sources:
                if s_item and isinstance(s_item.get('routes'), list):
                    for sr in s_item['routes']:
                        if isinstance(sr, dict) and str(sr.get('path') or '').startswith('/'):
                            sp = sr['path']
                            snap_by_norm[sp.rstrip('/') or '/'] = sp
            mod_r = _load_renderer_helper(root)
            aligned = []
            for r in routes:
                rn = r.rstrip('/') or '/'
                if rn in snap_by_norm:
                    aligned.append(snap_by_norm[rn])
                elif mod_r is not None and hasattr(mod_r, 'normalize_site_route'):
                    aligned.append(mod_r.normalize_site_route(root, r))
                else:
                    aligned.append(r)
            routes = list(dict.fromkeys(aligned))
    else:
        routes = _extract_routes(manifest_obj, snap_obj, explicit_routes, root=None if is_layer3_local else root)
    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()

    def make_ref(p):
        resolved = p.resolve()
        require(resolved.is_file() and root.resolve() in resolved.parents, 'Artifact must exist inside repository: ' + str(p))
        return {'path': str(resolved.relative_to(root.resolve())), 'sha256': sha(resolved.read_bytes())}

    cand_paths = [manifest_path.resolve()]
    chart_rel = manifest_obj.get('chartPath')
    if isinstance(chart_rel, str) and chart_rel.strip():
        cp = (root / chart_rel).resolve()
        if cp.is_file() and root.resolve() in cp.parents:
            cand_paths.append(cp)
    for extra in extra_candidates:
        cand_paths.append(extra.resolve())
    if snapshot_path:
        cand_paths.append(snapshot_path.resolve())
    for sp, _ in parsed_pairs:
        cand_paths.append(sp.resolve())
    candidates = [make_ref(p) for p in dict.fromkeys(cand_paths)]

    sources_by_path = {}
    if prev_obj:
        for s in prev_obj.get('sources', []):
            sp = inside(root, s['path'])
            if sp.is_file() and sha(sp.read_bytes()) == s.get('sha256'):
                sources_by_path[str(sp)] = dict(s)

    def add_source(p, scope_desc):
        if p is None:
            return
        rp = p.resolve()
        if not rp.is_file() or root.resolve() not in rp.parents or str(rp) in sources_by_path:
            return
        sources_by_path[str(rp)] = {
            **make_ref(rp),
            'checkedAt': now_iso,
            'refreshWhen': 'Whenever primary evidence or approved plan changes',
            'scope': scope_desc,
        }

    if readiness_path:
        add_source(readiness_path, 'Preparation readiness checklist and evidence verification')
    else:
        prep_ref = (manifest_obj.get('preparation') or {}).get('readiness')
        if isinstance(prep_ref, dict) and prep_ref.get('path'):
            add_source(inside(root, prep_ref['path']), 'Preparation readiness checklist and evidence verification')
        elif (manifest_path.parent / 'readiness.md').is_file():
            add_source(manifest_path.parent / 'readiness.md', 'Preparation readiness checklist and evidence verification')

    if chart_review_path:
        add_source(chart_review_path, 'Independent chart review approval and obligation verification')
    elif (manifest_path.parent / 'chart-review.json').is_file():
        add_source(manifest_path.parent / 'chart-review.json', 'Independent chart review approval and obligation verification')

    req_ref = (manifest_obj.get('request') or {}).get('source')
    if isinstance(req_ref, dict) and req_ref.get('path'):
        add_source(inside(root, req_ref['path']), 'Original intake brief and candidate scope record')

    for ev in manifest_obj.get('evidenceFiles', []):
        if isinstance(ev, dict) and ev.get('path'):
            add_source(inside(root, ev['path']), 'Inspected primary-source and preparation evidence')
    for s_extra in extra_sources:
        add_source(s_extra, 'Supplementary verified stage evidence artifact')

    counters = copy.deepcopy(prev_obj['reviewCounters']) if prev_obj else {'reviews': 0, 'reworks': 0}
    findings = copy.deepcopy(prev_obj['findings']) if prev_obj else []
    known_ids = {f['id'] for f in findings}
    for bh in (batch_handoffs or ()):
        bh_path = Path(bh).resolve()
        add_source(bh_path, 'Sealed sub-batch audit handoff provenance')
        bh_obj = read(bh_path)
        bh_c = bh_obj.get('reviewCounters') or {}
        counters['reviews'] += int(bh_c.get('reviews') or 0)
        counters['reworks'] += int(bh_c.get('reworks') or 0)
        for bf in (bh_obj.get('findings') or []):
            if isinstance(bf, dict) and bf.get('id') and bf['id'] not in known_ids:
                findings.append(copy.deepcopy(bf))
                known_ids.add(bf['id'])
    for sp, rp in parsed_pairs:
        add_source(rp, 'Recorded independent Phase 4 rendered-page audit report (reviewPair)')
        if not prev_obj and not batch_handoffs:
            counters['reviews'] += 1

    releasable_exhausted = []
    liability_blocked_exhausted = []
    rework_eligible = []
    passed_routes = []
    locked_pair_info = None

    if rev_obj is not None:
        add_source(review_path, 'Recorded independent Phase 4 rendered-page audit report')
        if phase in ('write', 'publish'):
            prev_rev_sha = (prev_obj or {}).get('review', {}).get('sha256') if prev_obj else None
            cur_rev_sha = sha(review_path.read_bytes())
            if prev_rev_sha != cur_rev_sha:
                counters['reviews'] += 1
        if phase == 'write':
            exhausted_paths = set()
            active_route_norms = {(r.rstrip('/') or '/') for r in routes}
            for r_item in rev_obj.get('routes', []):
                r_raw = r_item.get('path', '')
                r_norm = r_raw.rstrip('/') or '/'
                if r_norm in active_route_norms and r_item.get('verdict') == 'PASS':
                    passed_routes.append(r_raw)
            crp_path = root / '.claude/tools/content-review-policy.py'
            crp_mod = None
            if (root / '.claude/content-review-policy.json').is_file() and crp_path.is_file():
                spec_crp = importlib.util.spec_from_file_location('handoff_crp_guard', crp_path)
                crp_mod = importlib.util.module_from_spec(spec_crp)
                spec_crp.loader.exec_module(crp_mod)
                for r_item in rev_obj.get('routes', []):
                    r_raw = r_item.get('path', '')
                    r_norm = r_raw.rstrip('/') or '/'
                    if r_norm not in active_route_norms or r_item.get('verdict') != 'FAIL':
                        continue
                    try:
                        with crp_mod.Journal(root, canonical_base, r_norm) as journal:
                            cyc = journal.cycle
                    except (ValueError, KeyError, OSError):
                        cyc = None
                    if cyc is None:
                        rework_eligible.append(r_raw)
                        continue
                    last_r = crp_mod.last_authoritative_round(cyc)
                    max_r = cyc.get('maximumRounds', crp_mod.audit_limit(crp_mod.policy(root), cyc['profile'], cyc.get('lastRiskAssessment')))
                    used_r = last_r.get('number', len(cyc.get('rounds', [])))
                    if last_r.get('status') == 'complete' and used_r >= max_r:
                        exhausted_paths.add(r_norm)
                        if last_r.get('liabilityBlock'):
                            liability_blocked_exhausted.append(r_raw)
                        else:
                            releasable_exhausted.append(r_raw)
                    else:
                        rework_eligible.append(r_raw)
                require(
                    not ((releasable_exhausted or liability_blocked_exhausted) and not rework_eligible),
                    'All failing routes have exhausted their audit budget (0 rounds remaining; '
                    'publishAtAuditLimit=' + json.dumps(releasable_exhausted)
                    + ', liabilityBlocked=' + json.dumps(liability_blocked_exhausted)
                    + '). NEVER run --phase write on exhausted routes (post-cap edits invalidate the final audited snapshot while reserve refuses another round): '
                    'run auto-seal --phase publish directly on the final audited snapshot/review '
                    '(or project non-liability-blocked routes via content-review-policy.py project when liabilityBlocked is non-empty).'
                )
            else:
                for r_item in rev_obj.get('routes', []):
                    r_raw = r_item.get('path', '')
                    r_norm = r_raw.rstrip('/') or '/'
                    if r_norm in active_route_norms and r_item.get('verdict') == 'FAIL':
                        rework_eligible.append(r_raw)

            locked_releasable = list(dict.fromkeys(passed_routes + releasable_exhausted))
            if crp_mod is not None and snapshot_path is not None and locked_releasable and rework_eligible:
                proj_dir = out_path.parent.resolve()
                try:
                    proj_groups = _project_routes_with_admission_snapshots(
                        root, crp_mod, snapshot_path, review_path, locked_releasable, proj_dir, 'locked-r1'
                    )
                    if proj_groups:
                        locked_pair_info = [
                            {
                                'snapshot': str(ps.relative_to(root.resolve())),
                                'review': str(pr.relative_to(root.resolve())),
                                'routes': gr,
                            }
                            for ps, pr, gr in proj_groups
                        ]
                except (ValueError, KeyError, OSError):
                    locked_pair_info = None

            for r_idx, r_item in enumerate(rev_obj.get('routes', []), 1):
                if (r_item.get('path', '').rstrip('/') or '/') in exhausted_paths:
                    continue
                for f_idx, f_item in enumerate(r_item.get('findings', []), 1):
                    if isinstance(f_item, dict):
                        fid = str(f_item.get('id') or f'R{counters["reviews"]}-{r_idx}-F{f_idx}')
                        raw_ev = str(f_item.get('evidence') or f_item.get('description') or f_item.get('fix') or json.dumps(f_item))
                    else:
                        fid = f'R{counters["reviews"]}-{r_idx}-F{f_idx}'
                        raw_ev = str(f_item)
                    if len(raw_ev.strip()) < 30:
                        raw_ev = f'Route {r_item.get("path", "/")} audit finding: {raw_ev.strip()} (requires targeted fix)'
                    if fid not in known_ids:
                        findings.append({'id': fid, 'status': 'open', 'evidence': raw_ev})
                        known_ids.add(fid)
                for group_name in ('checks', 'factualReview'):
                    group = r_item.get(group_name)
                    if not isinstance(group, dict):
                        continue
                    for ck, cv in group.items():
                        if isinstance(cv, dict) and cv.get('status') == 'FAIL':
                            fid = f'R{counters["reviews"]}-{r_idx}-{group_name}-{ck}'
                            raw_ev = str(cv.get('evidence') or f'{group_name}.{ck} failed independent audit')
                            if len(raw_ev.strip()) < 30:
                                raw_ev = f'Route {r_item.get("path", "/")} {group_name}.{ck} FAIL: {raw_ev.strip()}'
                            if fid not in known_ids:
                                findings.append({'id': fid, 'status': 'open', 'evidence': raw_ev})
                                known_ids.add(fid)

    if phase == 'audit' and rework:
        counters['reworks'] += 1

    if phase == 'publish' and not is_layer3_local:
        snapshot_path, review_path, parsed_pairs = _auto_resolve_publish_pairs(
            root, manifest_path, out_path, resolved_job, routes,
            snapshot_path, review_path, parsed_pairs, sources_by_path,
        )
        for sp, rp in parsed_pairs:
            if not any(c.get('path') == str(sp.resolve().relative_to(root.resolve())) for c in candidates):
                candidates.append(make_ref(sp))
            add_source(rp, 'Projected independent Phase 4 rendered-page audit report (reviewPair)')

    default_actions = {
        'write': 'Execute approved Mindmap write actions, lint, and capture local rendered preview.',
        'audit': 'Independently audit captured rendered Mindmap routes against primary sources and editorial standards.',
        'publish': 'Publish exact independently reviewed Mindmap output to main and verify live.',
    }
    effective_next_action = (next_action or default_actions[phase]).strip()
    if phase == 'write' and (passed_routes or releasable_exhausted or liability_blocked_exhausted) and rework_eligible:
        locked_all = list(dict.fromkeys(passed_routes + releasable_exhausted + liability_blocked_exhausted))
        effective_next_action = (
            'DO NOT EDIT PASSED OR EXHAUSTED ROUTES (' + ', '.join(locked_all)
            + '); rework ONLY ' + ', '.join(rework_eligible) + '. ' + effective_next_action
        )
    draft = {
        'version': 1,
        'canonicalBase': canonical_base,
        'jobId': resolved_job,
        'producer': producer.strip(),
        'routes': routes,
        'nextAction': effective_next_action,
        'candidates': candidates,
        'sources': list(sources_by_path.values()),
        'findings': findings,
        'reviewCounters': counters,
    }
    if site_id:
        draft['siteId'] = site_id
    if previous_path:
        draft['previous'] = make_ref(previous_path)
    if parsed_pairs:
        draft['reviewPairs'] = [{'snapshot': make_ref(sp), 'review': make_ref(rp)} for sp, rp in parsed_pairs]
    else:
        if snapshot_path:
            draft['snapshot'] = make_ref(snapshot_path)
        if review_path and phase == 'publish':
            draft['review'] = make_ref(review_path)

    pending_draft = out_path.with_name(out_path.name + '.autodraft-' + uuid.uuid4().hex + '.json')
    try:
        if is_layer3_local:
            spec_l = importlib.util.spec_from_file_location('auto_local', root / '.claude/tools/workflow-local.py')
            local_mod = importlib.util.module_from_spec(spec_l); spec_l.loader.exec_module(local_mod)
            spec_d = importlib.util.spec_from_file_location('auto_dispatch', root / '.claude/tools/workflow-dispatch.local.py')
            disp_mod = importlib.util.module_from_spec(spec_d); spec_d.loader.exec_module(disp_mod)
            write_json(pending_draft, draft, local_mod)
            sealed = disp_mod.seal(root, pending_draft, out_path, local_mod, actor=actor, phase=phase)
            if pack_out:
                spec_c = importlib.util.spec_from_file_location('auto_ctx', root / '.claude/tools/workflow-context.py')
                ctx_mod = importlib.util.module_from_spec(spec_c); spec_c.loader.exec_module(ctx_mod)
                pkt = ctx_mod.projection(root, out_path, phase, local_mod)
                write_json(pack_out, pkt, local_mod)
                ctx_mod.check(root, pack_out, out_path, phase, local_mod)
        else:
            helper_api = api()
            write_json(pending_draft, draft, helper_api)
            sealed = seal(root, pending_draft, out_path, helper_api, actor=actor, phase=phase)
            if pack_out:
                pkt = focused(root, out_path, phase, actor)
                write_json(pack_out, pkt, helper_api)
    finally:
        if pending_draft.exists():
            pending_draft.unlink()

    res = {
        'status': 'sealed',
        'phase': phase,
        'jobId': resolved_job,
        'handoff': str(out_path.resolve().relative_to(root.resolve())),
        'routes': routes,
        'reviewCounters': sealed['reviewCounters'],
        'openFindings': sum(1 for f in sealed['findings'] if f.get('status') == 'open'),
    }
    if pack_out:
        res['contextPacket'] = str(pack_out.resolve().relative_to(root.resolve()))
    if passed_routes:
        res['lockedPassedRoutes'] = passed_routes
    if releasable_exhausted:
        res['lockedAtAuditLimitRoutes'] = releasable_exhausted
    if liability_blocked_exhausted:
        res['liabilityBlockedRoutes'] = liability_blocked_exhausted
    if rework_eligible:
        res['reworkEligibleRoutes'] = rework_eligible
        if review_path is not None:
            res['round2CaptureFlags'] = f"--only-rework-from {str(review_path.resolve().relative_to(root.resolve()))}"
    if locked_pair_info:
        if isinstance(locked_pair_info, list):
            res['lockedReviewPairs'] = locked_pair_info
            res['lockedReviewPair'] = locked_pair_info[0]
        else:
            res['lockedReviewPair'] = locked_pair_info
    role_agent = (
        f'.claude/agents/layer3-mindmap-{phase}.md'
        if is_layer3_local
        else f'.claude/agents/mindmap-{phase}.md'
    )
    phase_instr = {
        'write': _active_write_instructions(root, manifest_obj, rework_eligible or routes),
        'audit': '--instruction .claude/commands/mindmap-pass/phase-4-audit.md',
        'publish': '--instruction .claude/commands/mindmap-pass/phase-7-sitemap-indexnow.md --instruction .claude/commands/mindmap-pass/phase-9-commit-deliver.md',
    }[phase]
    pkt_flag = f" --context-packet {res['contextPacket']}" if pack_out else ''
    role_flag = f' --instruction {role_agent}' if is_layer3_local else ''
    run_parent = out_path.parent.resolve()
    rel_parent = str(run_parent.relative_to(root.resolve()))
    active_run_id = (str(run_id or os.environ.get('WORKFLOW_RUN_ID') or '').strip()) or None
    prior_preflight = None
    prior_mdoc = None
    reports_root = (root / 'reports').resolve()
    # NEVER auto-detect --reuse on a fresh Round-1 stage or fresh disjoint sub-batch (`not rework`):
    # disjoint sub-batches (Batch 2+) MUST run in a fresh spawned worker with epoch 1 and zero Batch-1 context bloat.
    if rework:
        pf_search_dirs = [run_parent]
        if (
            run_parent.parent != root.resolve()
            and run_parent.parent.name != 'reports'
            and run_parent.parent.parent != reports_root
            and root.resolve() in run_parent.parent.parents
        ):
            pf_search_dirs.append(run_parent.parent)
        pf_cands = []
        for sdir in pf_search_dirs:
            pf_cands.extend(sdir.glob(f'preflight-{phase}*'))
            if sdir.parent != reports_root and sdir.name != 'reports':
                pf_cands.extend(sdir.glob(f'*/preflight-{phase}*'))
        for cand in sorted(set(pf_cands), key=lambda p: p.stat().st_mtime if p.exists() else 0):
            mfile = cand / 'manifest.json'
            if mfile.is_file():
                try:
                    mdoc = json.loads(mfile.read_text(encoding='utf-8'))
                    if mdoc.get('phase') != phase or mdoc.get('delivered') != list(range(1, len(mdoc.get('parts') or []) + 1)):
                        continue
                    if active_run_id and str(mdoc.get('runId') or '') and str(mdoc.get('runId')) != active_run_id:
                        continue
                    href = mdoc.get('handoff')
                    if resolved_job and isinstance(href, str) and href:
                        hpath = (root / href).resolve()
                        if hpath.is_file() and root.resolve() in hpath.parents:
                            hdoc = json.loads(hpath.read_text(encoding='utf-8'))
                            if str(hdoc.get('jobId') or '') and str(hdoc.get('jobId')) != resolved_job:
                                continue
                    if actor and str(mdoc.get('actor') or '') != actor:
                        continue
                    prior_preflight = cand
                    prior_mdoc = mdoc
                except Exception:
                    pass
    next_pf_name = f'preflight-{phase}'
    if (run_parent / next_pf_name).exists():
        idx = 2
        while (run_parent / f'preflight-{phase}-r{idx}').exists():
            idx += 1
        next_pf_name = f'preflight-{phase}-r{idx}'
    reuse_flag = ''
    eff_run_id = active_run_id or '<RUN_ID>'
    eff_actor = actor or '<ACTOR>'
    eff_ctx_id = '<CONTEXT_ID>'
    eff_epoch = '<EPOCH>'
    res['spawnFreshWorker'] = not bool(rework)
    if prior_preflight is not None:
        reuse_rel = str(prior_preflight.resolve().relative_to(root.resolve()))
        reuse_flag = f' --reuse {reuse_rel}'
        res['autoDetectedReuseDir'] = reuse_rel
        if isinstance(prior_mdoc, dict):
            eff_run_id = str(prior_mdoc.get('runId') or eff_run_id)
            eff_actor = str(prior_mdoc.get('actor') or eff_actor)
            eff_ctx_id = str(prior_mdoc.get('contextId') or eff_ctx_id)
            eff_epoch = str(prior_mdoc.get('contextEpoch') or eff_epoch)
    if phase == 'publish' and not is_layer3_local:
        res['workerPrepareCommand'] = (
            'MAIN executes mechanical PUBLISH inline directly '
            '(deploy-run-to-main.sh push -> verify-live-urls.py -> deployment-evidence.py -> rendered-audit.py record-pairs); '
            'do NOT run workflow-preflight.py prepare --phase publish in MAIN.'
        )
    else:
        res['workerPrepareCommand'] = (
            f"python3 .claude/tools/workflow-preflight.py prepare --phase {phase} "
            f"--handoff {res['handoff']}{pkt_flag}{reuse_flag} --run-id {eff_run_id} "
            f"--actor {eff_actor} --context-id {eff_ctx_id} --context-epoch {eff_epoch} "
            f"--run-dir {rel_parent}/{next_pf_name}"
            f"{role_flag} {phase_instr}"
        )
    return res


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    q = sub.add_parser('seal'); q.add_argument('--draft', required=True); q.add_argument('--out', required=True)
    q = sub.add_parser('auto-seal')
    q.add_argument('--phase', choices=['write', 'audit', 'publish'], required=True)
    q.add_argument('--manifest', required=True, help='Path to approval-manifest.json')
    q.add_argument('--producer', required=True, help='Actor identity sealing this handoff')
    q.add_argument('--out', required=True, help='Immutable output handoff JSON path')
    q.add_argument('--job-id', help='Explicit jobId (defaults to approval-manifest.json jobId)')
    q.add_argument('--previous', help='Previous sealed handoff JSON path')
    q.add_argument('--snapshot', help='Captured rendered snapshot JSON path')
    q.add_argument('--review', help='Recorded Phase 4 review JSON path')
    q.add_argument('--review-pair', action='append', default=[], help='Publish review pair <SNAPSHOT_JSON>:<REVIEW_JSON> (repeatable)')
    q.add_argument('--batch-handoff', action='append', default=[], help='Completed sub-batch audit handoff path for multi-batch publish (repeatable)')
    q.add_argument('--chart-review', help='Independent chart-review.json path')
    q.add_argument('--readiness', help='Preparation readiness.md path')
    q.add_argument('--candidate', action='append', default=[], help='Additional candidate file path (repeatable)')
    q.add_argument('--source', action='append', default=[], help='Additional source evidence file path (repeatable)')
    q.add_argument('--route', action='append', default=[], help='Explicit route override when manifest targets are file paths')
    q.add_argument('--next-action', help='Custom nextAction summary')
    q.add_argument('--actor', help='Target stage actor for immediate independence check')
    q.add_argument('--pack-out', help='Optional focused context-packet JSON output path')
    q.add_argument('--rework', action='store_true', help='Increment rework counter for a Round-2+ rework handoff')
    q.add_argument('--run-id', help='Active workflow runId (prevents reusing stale preflight receipts from older runs)')
    q = sub.add_parser('check'); q.add_argument('--handoff', required=True)
    q = sub.add_parser('reconcile-findings'); q.add_argument('--handoff', required=True); q.add_argument('--review', required=True); q.add_argument('--out', required=True)
    q = sub.add_parser('snapshot'); q.add_argument('--file', required=True); q.add_argument('--directory', required=True)
    args = parser.parse_args(argv)
    if args.command == 'seal':
        seal(ROOT, inside(ROOT, args.draft), inside(ROOT, args.out), api())
    elif args.command == 'auto-seal':
        res = auto_seal(
            ROOT, args.phase, inside(ROOT, args.manifest), args.producer, inside(ROOT, args.out),
            job_id=args.job_id,
            previous_path=inside(ROOT, args.previous) if args.previous else None,
            snapshot_path=inside(ROOT, args.snapshot) if args.snapshot else None,
            review_path=inside(ROOT, args.review) if args.review else None,
            chart_review_path=inside(ROOT, args.chart_review) if args.chart_review else None,
            readiness_path=inside(ROOT, args.readiness) if args.readiness else None,
            extra_candidates=[inside(ROOT, c) for c in args.candidate],
            extra_sources=[inside(ROOT, s) for s in args.source],
            explicit_routes=args.route,
            next_action=args.next_action,
            actor=args.actor,
            pack_out=inside(ROOT, args.pack_out) if args.pack_out else None,
            rework=args.rework,
            review_pairs=args.review_pair,
            batch_handoffs=[inside(ROOT, bh) for bh in args.batch_handoff],
            run_id=args.run_id,
        )
        print(json.dumps(res, indent=2))
    elif args.command == 'check':
        h = handoff_check(ROOT, inside(ROOT, args.handoff))
        print(json.dumps({'jobId': h['jobId'], 'status': 'evidence-current-not-an-approval'}))
    elif args.command == 'snapshot':
        print(json.dumps(snapshot(ROOT, inside(ROOT, args.file), inside(ROOT, args.directory), api())))
    else:
        reconcile_findings(ROOT, inside(ROOT, args.handoff), inside(ROOT, args.review), inside(ROOT, args.out), api())


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        import sys
        print('BLOCKED: ' + str(exc), file=sys.stderr)
        sys.exit(1)

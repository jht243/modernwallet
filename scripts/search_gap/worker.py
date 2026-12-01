#!/usr/bin/env python3
"""Search-to-article intake and completion gate; stdlib only, no mindmap changes."""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
import uuid


def read(path):
    return json.loads(Path(path).read_text())


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


class Store:
    def __init__(self):
        self.url = os.environ.get('SUPABASE_URL', '').rstrip('/')
        self.key = os.environ.get('SUPABASE_SERVICE_ROLE_KEY', '')
        require(self.url and self.key, 'Supabase credentials missing; intake failed, not empty')

    def request(self, path, method='GET', body=None):
        headers = {'apikey': self.key, 'Authorization': 'Bearer '+self.key,
                   'Content-Type': 'application/json', 'Prefer': 'return=representation'}
        req = urllib.request.Request(self.url+'/rest/v1/'+path, method=method,
                                     headers=headers, data=json.dumps(body).encode() if body is not None else None)
        with urllib.request.urlopen(req, timeout=60) as response:
            raw = response.read()
            return json.loads(raw) if raw else None

    def pending(self, site):
        self.request('rpc/search_gap_harvest', 'POST', {'p_site': site})
        rows, offset = [], 0
        while True:
            # Parked observations (jobs-park.sql) stay unresolved but belong to their parked job.
            params = urllib.parse.urlencode({'site': 'eq.'+site, 'resolved_at': 'is.null',
                'resolution->parked': 'is.null',
                'select': 'event_id,payload', 'order': 'event_id.asc', 'limit': 500, 'offset': offset})
            page = self.request('search_gap_queue?'+params)
            require(isinstance(page, list), 'Invalid intake response')
            rows.extend(page)
            if len(page) < 500:
                return rows
            offset += len(page)

    def resolve(self, site, ids, receipt):
        # Only exact observations in the saved intake; later repeats remain pending.
        for i in range(0, len(ids), 100):
            params = urllib.parse.urlencode({'site': 'eq.'+site,
                'event_id': 'in.('+','.join(ids[i:i+100])+')', 'resolved_at': 'is.null'})
            self.request('search_gap_queue?'+params, 'PATCH', {
                'resolution': receipt, 'resolved_at': dt.datetime.now(dt.timezone.utc).isoformat()})


def intake(site, store, output):
    import re
    rows = store.pending(site)
    groups = {}
    spam_ids = []
    for row in rows:
        p = row['payload']
        raw_term = str(p.get('term') or '')
        term = ' '.join(raw_term.lower().split())
        if re.search(r'[\u0400-\u04ff\u0590-\u08ff\u0900-\u0dff\u0e00-\u0eff\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]', term) and not re.search(r'[a-z]', term):
            spam_ids.append(row['event_id'])
            continue
        kind = 'chat' if p.get('source') == 'chatbot' else 'search'
        key = hashlib.sha256((kind+'\0'+term).encode()).hexdigest()
        c = groups.setdefault(key, {'id': key, 'term': p['term'], 'kind': kind,
            'count': 0, 'paths': [], 'eventIds': [], 'firstSeen': p['created_at'], 'lastSeen': p['created_at']})
        c['count'] += 1
        c['eventIds'].append(row['event_id'])
        c['firstSeen'] = min(c['firstSeen'], p['created_at'])
        c['lastSeen'] = max(c['lastSeen'], p['created_at'])
        if p.get('path') and p['path'] not in c['paths']:
            c['paths'].append(p['path'])
    if spam_ids and hasattr(store, 'resolve'):
        store.resolve(site, spam_ids, {
            'autoFiltered': 'non-latin-spam',
            'decision': {'status': 'dropped', 'reason': 'Auto-dropped non-Latin bot/spam query with zero English characters.'},
        })
    packet = {'ok': True, 'site': site, 'runId': uuid.uuid4().hex,
              'candidateCount': len(groups), 'candidates': list(groups.values()),
              'bootstrapSince': '2026-11-01T00:00:00Z', 'pendingEventCount': len(rows) - len(spam_ids)}
    path = Path(output) if output else Path('reports/search-gap/intakes')/(packet['runId']+'.json')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(packet, ensure_ascii=False, indent=2)+'\n')
    return dict(packet, intakeFile=str(path), intakeSha256=digest(path))


def verification_directory(prefix):
    # The renderer binds captured files to the repository. Always supply an
    # in-repo directory, including on hosts where TMPDIR is shared or external.
    folder = Path('reports/search-gap').resolve()
    folder.mkdir(parents=True, exist_ok=True)
    return tempfile.TemporaryDirectory(prefix=prefix, dir=folder)


def recovery_preview(artifacts, approved, check_render):
    """Reconcile a historical live-only review using a separately running current build.

    The original approval remains unchanged and is never described as prepublication.
    """
    import importlib.util
    import re
    proof = artifacts.get('postPublicationRecovery', {})
    require(proof.get('method') == 'retrospective-exact-render',
            'Live-only historical approval needs explicit retrospective recovery evidence')
    require(proof.get('originalApprovedSha256') == digest(artifacts['approved']),
            'Recovery must retain the exact original approval')
    commit = proof.get('publishedCommit', '')
    require(re.fullmatch('[0-9a-f]{40}', commit) is not None,
            'Use the original actually published full commit')
    from publication_history import published
    published(commit)
    preview = read(proof['preview'])
    require(urllib.parse.urlsplit(preview['baseUrl']).hostname in ('127.0.0.1','localhost','::1'),
            'Retrospective recovery requires an independently running local build')
    require(preview['manifest'] == approved['manifest'], 'Recovery preview scope changed')
    require(dt.datetime.fromisoformat(preview['capturedAt'].replace('Z','+00:00')) >
            dt.datetime.fromisoformat(approved['capturedAt'].replace('Z','+00:00')),
            'Retain the original review date and the actual later reconciliation date')
    require({r['path']:r['fingerprint'] for r in preview['routes']} ==
            {r['path']:r['fingerprint'] for r in approved['routes']},
            'Recovery build differs from the independently reviewed output')
    if check_render:
        helper = Path('.claude/tools/rendered-audit.py').resolve()
        spec = importlib.util.spec_from_file_location('search_recovery_renderer', helper)
        renderer = importlib.util.module_from_spec(spec);spec.loader.exec_module(renderer)
        renderer.compare(approved,preview,read(artifacts['review']),require_live=False)
        with verification_directory('search-gap-recovery-preview-') as folder:
            fresh = renderer.capture(approved['manifest'],preview['baseUrl'],str(Path(folder)/'preview.json'),comparison_only=True)
            renderer.compare(approved,fresh,read(artifacts['review']),require_live=False)
    return proof


def metadata_coverage(completion):
    """Reuse an actual independent metadata audit for exact unchanged index entries."""
    import ast
    import re
    covered=set()
    for proof in completion.get('metadataOnly',[]):
        commit=proof['sourceCommit']
        require(re.fullmatch('[0-9a-f]{40}',commit),'Metadata approval needs its actual saved source commit')
        for name in ('manifest','auditReceipt','approvedValues'):
            path=proof[name]
            require(not Path(path).is_absolute() and '..' not in Path(path).parts and path.startswith('reports/'),'Internal retained metadata evidence required')
            raw=subprocess.check_output(['git','show',commit+':'+path])
            require(raw==Path(path).read_bytes(),'Original metadata evidence changed')
        manifest=read(proof['manifest']);audit=read(proof['auditReceipt'])
        require(manifest['chartPath']==completion['chart'],'Metadata action belongs to another chart')
        require(audit.get('verdict')=='PASS' and audit.get('auditor') and audit['auditor']!=audit.get('author') and audit['author']==manifest['author'],'Actual independent metadata judgment required')
        action=next(a for a in manifest['actions'] if a['id']==proof['actionId'])
        require(action['bucket']=='update existing metadata' and action['target']==proof['sourceFile'],'Metadata proof cannot substitute for an article change')
        require(audit.get('routes',{}).get(proof['sourceFile']+' ('+proof['actionId']+')')=='PASS','Original auditor did not approve this metadata action')
        source=Path(proof['sourceFile'])
        require(not source.is_absolute() and '..' not in source.parts,'Internal metadata source required')
        expected=read(proof['approvedValues']);current={}
        for node in ast.parse(source.read_bytes()).body:
            target=node.target if isinstance(node,ast.AnnAssign) else node.targets[0] if isinstance(node,ast.Assign) else None
            if isinstance(target,ast.Name) and target.id==proof['assignment'] and isinstance(node.value,ast.Dict):
                for key,value in zip(node.value.keys,node.value.values):
                    if isinstance(key,ast.Constant) and key.value in expected:current[key.value]=ast.literal_eval(value)
        require(current==expected,'Reviewed search-index entries changed; retain the actual findings')
        require(set(proof['paths'])<=set(expected),'Metadata coverage includes an unreviewed destination')
        require(not any(a.get('target') in proof['paths'] and a.get('bucket')!='update existing metadata' for a in manifest['actions']),'An article action still requires its complete rendered review')
        covered.update(proof['paths'])
    return covered


def _norm_route(path):
    s = str(path or '').strip()
    return (s.rstrip('/') or '/') if s.startswith('/') else s


def _helper_supports_cli_cache_bust(helper):
    p = Path(helper)
    return p.is_file() and '--cache-bust' in p.read_text(encoding='utf-8', errors='ignore')


def validate_render_groups(site, changed, rendered, check_render):
    # Each immutable projection retains its own admission, reviewer and exact live evidence.
    groups = rendered if isinstance(rendered, list) else [rendered]
    require(groups and all(isinstance(group, dict) for group in groups), 'Missing rendered approval group')
    covered = set()
    for artifacts in groups:
        approved = read(artifacts['approved'])
        host = urllib.parse.urlsplit(approved['manifest']['canonicalBase']).hostname or ''
        require(host.removeprefix('www.') == site.removeprefix('www.'), 'Cross-site render refused')
        preview_host = urllib.parse.urlsplit(approved['baseUrl']).hostname or ''
        recovery = artifacts.get('postPublicationRecovery')
        if recovery or not preview_host or preview_host.removeprefix('www.') == host.removeprefix('www.'):
            require(artifacts.get('postPublicationRecovery'),
                    'Approved candidate must be rendered separately from production; two live captures cannot prove publication matches a reviewed preview')
            recovery_preview(artifacts,approved,check_render)
        paths = {_norm_route(r['path']) for r in approved['routes']}
        require(paths and not covered.intersection(paths), 'Duplicate or empty approval subset')
        covered.update(paths)
        if check_render:
            helper = str(Path('.claude/tools/rendered-audit.py'))
            subprocess.run([sys.executable, helper, 'check', '--snapshot', artifacts['approved'],
                            '--review', artifacts['review']] + ([] if recovery else ['--recapture']), check=True, capture_output=True)
            subprocess.run([sys.executable, helper, 'compare', '--approved', artifacts['approved'],
                            '--live', artifacts['live'], '--review', artifacts['review']], check=True, capture_output=True)
            # A saved live receipt alone cannot establish what is served now.
            with verification_directory('search-gap-live-') as folder:
                manifest = Path(folder)/'manifest.json'
                manifest.write_text(json.dumps(approved['manifest']))
                fresh = str(Path(folder)/'live.json')
                cli_cb = _helper_supports_cli_cache_bust(helper)
                capture_cmd = [sys.executable, helper, 'capture', '--manifest', str(manifest),
                               '--base-url', approved['manifest']['canonicalBase'], '--out', fresh]
                if cli_cb:
                    capture_cmd.append('--cache-bust')
                subprocess.run(capture_cmd, check=True, capture_output=True)
                try:
                    subprocess.run([sys.executable, helper, 'compare', '--approved', artifacts['approved'],
                        '--live', fresh, '--review', artifacts['review']], check=True, capture_output=True)
                except subprocess.CalledProcessError as err:
                    stderr_txt = (err.stderr.decode('utf-8', errors='ignore')
                                  if isinstance(err.stderr, (bytes, bytearray)) else str(err.stderr or ''))
                    if cli_cb or 'Rendered content differs:' not in stderr_txt or not Path(helper).is_file():
                        raise
                    import importlib.util
                    spec = importlib.util.spec_from_file_location('search_live_renderer', Path(helper).resolve())
                    renderer = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(renderer)
                    fresh_cb = str(Path(folder)/'live-cb.json')
                    snap = renderer.capture(approved['manifest'], approved['manifest']['canonicalBase'], fresh_cb,
                                            approved.get('domDir'), cache_bust=True)
                    renderer.valid_snapshot(snap)
                    subprocess.run([sys.executable, helper, 'compare', '--approved', artifacts['approved'],
                        '--live', fresh_cb, '--review', artifacts['review']], check=True, capture_output=True)
    require({_norm_route(p) for p in changed} <= covered, 'Render does not cover published routes')


def _quarantined_route_or_item(candidate_id, paths):
    q_dir = Path('reports/quarantine')
    if not q_dir.is_dir():
        return False
    want_slugs = {str(p).strip('/').rsplit('/', 1)[-1].lower() for p in (paths or []) if isinstance(p, str) and p.strip('/')}
    want_routes = {_norm_route(p) for p in (paths or []) if isinstance(p, str) and p.startswith('/')}
    for tf in q_dir.rglob('*.json'):
        try:
            doc = json.loads(tf.read_text(encoding='utf-8'))
        except Exception:
            continue
        if not isinstance(doc, dict) or doc.get('status') != 'quarantined':
            continue
        if doc.get('itemId') == candidate_id:
            return True
        if str(doc.get('itemId') or '').lower() in want_slugs:
            return True
        doc_routes = {_norm_route(r) for r in (doc.get('routes') or []) if isinstance(r, str) and r.startswith('/')}
        if doc_routes & want_routes:
            return True
    return False


def _chart_matches_reviewed_sha(chart_path, expected_sha):
    if not isinstance(expected_sha, str) or len(expected_sha) != 64:
        return False
    if Path(chart_path).is_file() and digest(chart_path) == expected_sha:
        return True
    reports_dir = Path('reports')
    if reports_dir.is_dir():
        for blob in reports_dir.glob(f'**/blobs/{expected_sha}/*'):
            if blob.is_file() and digest(blob) == expected_sha:
                return True
    return False


def decisions_match_review(review, decisions):
    """Return True when decisions match the signed receipt directly or via approved pending-to-published/quarantined transitions."""
    exact_sha = hashlib.sha256(json.dumps(decisions, sort_keys=True).encode()).hexdigest()
    if review.get('decisionsSha256') == exact_sha:
        return True
    pending_decisions = review.get('pendingDecisions')
    return (
        isinstance(pending_decisions, list)
        and review.get('decisionsSha256') == hashlib.sha256(json.dumps(pending_decisions, sort_keys=True).encode()).hexdigest()
        and {d.get('id') for d in pending_decisions} == {d.get('id') for d in decisions}
        and all(
            pd == cd or (
                pd.get('id') == cd.get('id')
                and pd.get('status') == 'pending'
                and (
                    (
                        cd.get('status') == 'published'
                        and bool(pd.get('paths'))
                        and {_norm_route(p) for p in (pd.get('paths') or [])} <= {_norm_route(p) for p in (cd.get('paths') or [])}
                    )
                    or (
                        cd.get('status') == 'dropped'
                        and _quarantined_route_or_item(pd.get('id'), pd.get('paths') or [])
                    )
                )
            )
            for pd, cd in zip(sorted(pending_decisions, key=lambda x: x['id']), sorted(decisions, key=lambda x: x['id']))
        )
    )


def validate_decisions(packet, completion):
    """Decision accounting and independent chart review, without render evidence."""
    require(completion['site'] == packet['site'] and completion['runId'] == packet['runId'], 'Wrong site/run')
    chart = completion['chart']
    review = read(completion['chartReview'])
    require(review.get('verdict') == 'PASS' and review.get('reviewer') and review.get('author')
            and review['reviewer'] != review['author'], 'Independent chart decision review required')
    require(_chart_matches_reviewed_sha(chart, review.get('chartSha256')), 'Chart changed after decision review')
    require(review.get('intakeSha256') == completion.get('intakeSha256'), 'Review must bind exact intake')
    candidates = {c['id']: c for c in packet['candidates']}
    decisions = completion['decisions']
    require(len(decisions) == len(candidates) and {d['id'] for d in decisions} == set(candidates),
            'Every candidate needs exactly one decision, including pending work')
    if not decisions_match_review(review, decisions):
        require(False, 'Dispositions differ from independent chart review — sign final completion.decisions in chartReview.decisionsSha256')
    for decision in decisions:
        require(decision['status'] in ('published', 'no-addition', 'dropped', 'pending'), 'Invalid decision')
        require(len(decision.get('reason', '').strip()) >= 20, 'Concrete reason required')
        require(decision['status'] != 'published' or decision.get('paths'), 'Published decision lacks routes')
    return decisions


def validate_completion(packet, completion, check_render=True):
    decisions = validate_decisions(packet, completion)
    changed = {p for d in decisions if d['status'] == 'published' for p in d.get('paths', [])}
    changed -= metadata_coverage(completion)
    require(all(d.get('paths') for d in decisions if d['status'] == 'published'), 'Published decision lacks routes')
    if changed:
        validate_render_groups(packet['site'], changed, completion['rendered'], check_render)
    return decisions


def finish(intake_path, completion_path, store):
    packet, completion = read(intake_path), read(completion_path)
    require(completion.get('intakeSha256') == digest(intake_path), 'Intake changed')
    decisions = validate_completion(packet, completion)
    # Validate all evidence before resolving any observation. Pending is never acknowledged.
    for decision in decisions:
        if decision['status'] != 'pending':
            ids = next(c['eventIds'] for c in packet['candidates'] if c['id'] == decision['id'])
            store.resolve(packet['site'], ids, {'runId': packet['runId'], 'decision': decision,
                'completionSha256': digest(completion_path), 'chartReviewSha256': digest(completion['chartReview'])})
    pending = sum(d['status'] == 'pending' for d in decisions)
    return {'ok': not pending, 'status': 'failure' if pending else 'success', 'pendingCandidates': pending,
            'site': packet['site'], 'runId': packet['runId']}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=['list-gaps', 'finish'])
    parser.add_argument('--site', required=True)
    parser.add_argument('--out')
    parser.add_argument('--intake')
    parser.add_argument('--completion')
    # Legacy routine prompts still pass these. They must never cap or age out pending work.
    parser.add_argument('--days'); parser.add_argument('--limit'); parser.add_argument('--min-count')
    a = parser.parse_args()
    store = Store()
    if a.command == 'list-gaps':
        result = intake(a.site, store, a.out)
    else:
        require(read(a.intake)['site'] == a.site, 'Cross-site completion refused')
        result = finish(a.intake, a.completion, store)
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result['ok'] else 1


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as e:
        print(json.dumps({'ok': False, 'status': 'failure', 'error': type(e).__name__+': '+str(e)}))
        sys.exit(1)

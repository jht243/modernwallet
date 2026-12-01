#!/usr/bin/env python3
"""Restore lost round-1 content-review journal history for 7 routes (owner-run).

Mid-run, the recorded round-1 events for these routes disappeared from
reports/content-review-journals/ (cause not identified). The policy tool's own
content-addressed copies of the full hash-chained journals still exist in
reports/content-review-evidence/. This script:
  1. verifies each copy's hash chain and identity key,
  2. moves any current (stray, post-loss) journal aside into this folder,
  3. writes the exact copied bytes back as the journal,
  4. points the private .git anchor at the restored head.
Round 1 (FAIL) stays counted, so the pending round-2 audit is still the LAST one.
Run from the repo root:  python3 reports/mindmap-pass/2026-11-30-musk-child-share/journal-repair/restore-journals.py
"""
import glob, hashlib, json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PLAN = {  # route -> evidence copy (prefix) holding begin / reserve / record(round-1 FAIL)
    '/guides/elon-musk-spacex-share-for-kids': '2e1310e9',
    '/guides/trump-account-donations': '5e1ff124',
    '/guides/trump-account-scams': '8c56a54e',
    '/guides/how-to-buy-spacex-stock': '924e031b',
    '/guides/space-etfs-with-spacex-exposure': '79c8b3db',
    '/guides/how-to-claim-a-trump-account': 'ae2f8cb3',
    '/guides/how-to-open-a-custodial-brokerage-account-for-kids': '19d4b063',
}
canon = lambda v: json.dumps(v, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
git_dir = subprocess.check_output(['git', 'rev-parse', '--git-common-dir'], text=True).strip()
log = []
for route, prefix in PLAN.items():
    [src] = glob.glob(f'reports/content-review-evidence/{prefix}*.jsonl')
    raw = open(src, 'rb').read()
    events = [json.loads(l) for l in raw.splitlines()]
    prev = None
    for e in events:
        unsigned = {k: v for k, v in e.items() if k != 'eventSha256'}
        assert e['previous'] == prev and hashlib.sha256(canon(unsigned)).hexdigest() == e['eventSha256'], src
        prev = e['eventSha256']
    ident = events[0]['identity']
    assert ident['route'] == route and events[-1]['kind'] == 'record', src
    key = hashlib.sha256(canon(ident)).hexdigest()
    journal = f'reports/content-review-journals/{key}.jsonl'
    anchor = f'{git_dir}/content-review-policy/{key}.head'
    entry = {'route': route, 'key': key, 'restoredFrom': src, 'restoredHead': prev}
    if os.path.exists(journal):
        current = open(journal, 'rb').read()
        if not raw.startswith(current):
            shutil.copy(journal, os.path.join(HERE, key + '.displaced.jsonl'))
            entry['displaced'] = True
    if os.path.exists(anchor):
        entry['previousAnchor'] = open(anchor).read().strip()
    open(journal, 'wb').write(raw)
    os.makedirs(os.path.dirname(anchor), exist_ok=True)
    open(anchor, 'w').write(prev + '\n'); os.chmod(anchor, 0o600)
    log.append(entry)
    print('restored', route, [e['kind'] for e in events][-3:])
json.dump({'at': '2026-12-01', 'entries': log}, open(os.path.join(HERE, 'repair-log.json'), 'w'), indent=2)
print('done; log at', os.path.join(HERE, 'repair-log.json'))

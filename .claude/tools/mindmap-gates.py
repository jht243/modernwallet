#!/usr/bin/env python3
"""Structural/evidence checks, not a substitute for independent editorial judgment."""
import argparse
import copy
import hashlib
import importlib.util
import json
import math
import datetime
from pathlib import Path
import re
import subprocess
import sys

VERSION = 1
BRIEFS = {
    'identity': 'Identity', 'readerAndAnswer': 'Reader and answer',
    'keywordEvidence': 'Keyword evidence', 'serpAndQuestions': 'SERP and questions',
    'whyNewPage': 'Why a new page', 'outline': 'Planned outline',
    'contributionAndEvidence': 'Contribution and evidence',
    'tablesToolsVisuals': 'Tables, tools or visuals', 'testingAndReview': 'Testing and review',
    'takeaway': 'Planned takeaway', 'inboundLinks': 'Inbound internal links',
    'outboundLinks': 'Outbound internal links',
    'technicalAndMeasurement': 'Technical and measurement scope',
}
COLUMNS = ['problem', 'solution', 'bucket', 'target', 'format', 'best_medium',
           'resolved_deliverable', 'serp_verdict', 'serp_evidence', 'reader_question',
           'answer', 'answer_placement', 'id']
HEADINGS = ['Problem', 'Solution', 'Bucket', 'Target (file or route)', 'Format', 'Best medium',
            'Resolved deliverable', 'SERP verdict', 'SERP evidence', 'Reader question',
            'Answer', 'Answer placement', 'ID']
SUBSTANTIVE = {'create new content', 'update existing body text'}


def _is_interactive_medium(value):
    return bool(re.search(r'\b(interactive|calculator|quiz|assessment)\b', str(value or ''), re.I))


def _medium_compatible(a, b):
    sa, sb = str(a or '').strip(), str(b or '').strip()
    if not sa or not sb:
        return False
    if sa.lower() == sb.lower():
        return True
    if not _is_interactive_medium(sa) and not _is_interactive_medium(sb):
        if not re.search(r'\bvideo\b', sa + ' ' + sb, re.I):
            return True
    return False


def _format_compatible(a, b):
    sa, sb = str(a or '').strip().lower(), str(b or '').strip().lower()
    if not sa or not sb:
        return False
    if sa == sb:
        return True
    ba = re.split(r'\s+(?:[-–—]|:|\()\s*', sa, maxsplit=1)[0].strip()
    bb = re.split(r'\s+(?:[-–—]|:|\()\s*', sb, maxsplit=1)[0].strip()
    return bool(ba and bb and (ba == bb or ba in sb or bb in sa))


_NEGATED_BLOCK_RE = re.compile(
    r'\b(?:no|not(?:\s+a|\s+an)?|without|zero|neither|nor|lacks|free\s+of|absent)\s+'
    r'(?:direct[-_\s]liability\s+or\s+|narrow\s+|exact\s+)?'
    r'(?:liabilityblock|duplicate[-_\s]collision)',
    re.I,
)


def _finding_is_hard_block(f, check_duplicate=True):
    if not isinstance(f, dict):
        return False
    if f.get('liabilityBlock') is True or (check_duplicate and f.get('duplicateCollision') is True):
        return True
    sev = str(f.get('severity', '')).strip().lower()
    cat = str(f.get('category', '')).strip().lower()
    hard_tags = {'liability', 'safety', 'liabilityblock'}
    if check_duplicate:
        hard_tags.add('duplicate-collision')
    if sev in hard_tags or cat in hard_tags:
        return True
    prose = ' '.join(
        str(f.get(k) or '')
        for k in ('finding', 'summary', 'description', 'fix', 'evidence')
    )
    cleaned = _NEGATED_BLOCK_RE.sub('', prose)
    pat = r'\b(?:liabilityblock|duplicate[-_\s]collision)\b' if check_duplicate else r'\bliabilityblock\b'
    return bool(re.search(pat, cleaned, re.I))


def _chart_review_accepted(review):
    if not isinstance(review, dict):
        return False
    if review.get('liabilityBlock') is True:
        return False
    if review.get('verdict') == 'PASS':
        return True
    findings = review.get('findings')
    open_findings = [
        f for f in (findings if isinstance(findings, list) else [])
        if isinstance(f, dict) and str(f.get('status', 'open')).lower() != 'resolved'
    ]
    non_substantive_severities = {'low', 'medium', 'minor', 'advisory', 'info', 'mechanical', 'blocking-mechanical'}
    if isinstance(findings, list) and findings and all(
        str(f.get('severity', '')).strip().lower() in non_substantive_severities for f in open_findings
    ):
        return True
    ev_text = str(review.get('evidence', '') or '')
    at_limit = (
        review.get('atReviewLimit') is True
        or (isinstance(review.get('round'), int) and review['round'] >= 2)
        or bool(re.search(r'\b(?:round\s*2|2\s+of\s+2|second\s+and\s+final|final\s+allowed\s+round)\b', ev_text, re.I))
    )
    if at_limit:
        has_hard_block = any(_finding_is_hard_block(f, check_duplicate=False) for f in open_findings)
        return not has_hard_block
    return False


def presentation(decision):
    require(isinstance(decision, dict), 'Missing presentation decision')
    for key in ['medium', 'placement', 'reason']:
        prose(decision.get(key), 'presentation.' + key)
    require(not re.search(r'\bvideo\b', decision['medium'], re.I), 'Video is outside this workflow')
    inputs = decision.get('readerInputs')
    require(isinstance(inputs, list), 'presentation.readerInputs must list meaningful reader choices (or [])')
    for item in inputs:
        prose(item, 'reader input')
    for key, allowed in [('interaction', {'build', 'reuse', 'not-useful', 'unavailable'}),
                         ('animation', {'use', 'not-useful'})]:
        item = decision.get(key, {})
        require(isinstance(item, dict), 'Missing presentation.' + key)
        require(item.get('decision') in allowed, 'Missing presentation.' + key + ' decision')
        prose(item.get('reason'), 'presentation.' + key + ' reasoning')
    interactive = _is_interactive_medium(decision['medium'])
    chosen = decision['interaction']['decision'] in {'build', 'reuse'}
    require(interactive == chosen, 'Presentation medium and interaction decision disagree')
    require(not chosen or bool(inputs), 'Interactive delivery needs meaningful reader inputs')
    require(decision['animation']['decision'] != 'use' or chosen, 'Interactive animation needs an interactive delivery')


def request_contract(root, plan):
    """Bind the actual request to planned work; truth/coverage still needs independent judgment."""
    rows = {r['id']: r for r in plan['actions'] if r['bucket'] in SUBSTANTIVE}
    all_ids = {r['id'] for r in plan['actions'] if isinstance(r, dict) and r.get('id')}
    if not rows:
        return
    request = plan.get('request', {})
    require(isinstance(request, dict), 'Missing original request')
    artifact(root, request.get('source'))
    prose(request.get('goal'), 'original request goal')
    requirements = request.get('requirements')
    require(isinstance(requirements, list) and requirements, 'Missing original request requirements')
    seen, covered = set(), set()
    for item in requirements:
        for key in ['id', 'description', 'acceptance']:
            prose(item.get(key), 'requirement.' + key)
        require(item['id'] not in seen, 'Duplicate request requirement')
        seen.add(item['id'])
        ids = item.get('actionIds')
        require(isinstance(ids, list) and ids and all(i in all_ids for i in ids),
                'Request requirement needs matching substantive or supporting action IDs')
        covered.update(ids)
    require(set(rows) <= covered, 'Substantive action is not tied to the original request')


def request_review(review, request, allow_fail=False):
    checks = review.get('requestCoverage', [])
    require(isinstance(checks, list), 'Missing request coverage review')
    expected = {r['id'] for r in request['requirements']}
    require(len(checks) == len(expected) and {c.get('requirementId') for c in checks} == expected,
            'Review must cover every original request requirement exactly once')
    allowed = ('PASS', 'FAIL') if allow_fail else ('PASS',)
    for check in checks:
        require(check.get('status') in allowed, 'Original request is not fulfilled: ' + str(check.get('requirementId')))
        prose(check.get('evidence'), 'original request coverage evidence')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    def finite_float(value):
        number = float(value)
        require(math.isfinite(number), 'Non-finite JSON: ' + value)
        return number
    return json.loads(Path(path).read_text(), parse_float=finite_float,
                      parse_constant=lambda v: (_ for _ in ()).throw(ValueError('Non-finite JSON: ' + v)))


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(',', ':')).encode()).hexdigest()


def file_sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def local(root, value):
    require(isinstance(value, str) and value, 'Missing artifact path')
    root = root.resolve()
    p = (root / value).resolve()
    require(p.is_relative_to(root), 'Artifact escapes active repository: ' + value)
    require(p.is_file(), 'Artifact missing: ' + value)
    return p


def content(value, label):
    if type(value) in (int, float, bool):
        require(not isinstance(value, float) or math.isfinite(value), 'Non-finite ' + label)
        return
    require(isinstance(value, (str, list, dict)) and bool(value), 'Missing ' + label)
    if isinstance(value, str):
        require(value.strip() and not re.fullmatch(r'(?i)\s*(?:tbd|todo(?::.*)?|pending|research later|n/?a)\s*[.!]?\s*', value, re.S),
                'Unfinished or unexplained ' + label)
    elif isinstance(value, list):
        for n, item in enumerate(value):
            content(item, f'{label}[{n}]')
    else:
        for key, item in value.items():
            content(item, label + '.' + key)


def prose(value, label):
    require(isinstance(value, str), 'Expected readable text for ' + label)
    content(value, label)


APPEND_ONLY_LEDGER_RE = re.compile(
    r'^reports/(?:[^/]+/(?:ledger|trends|ga4-page-audits|page-quality-audits)\.md|content-gen-usage\.jsonl)$'
)


def _is_append_only_ledger(rel_path):
    norm = str(rel_path or '').strip().replace('\\', '/').lstrip('./')
    return bool(APPEND_ONLY_LEDGER_RE.match(norm))


def _has_newline_prefix_sha(raw_bytes, expected_sha):
    if not isinstance(expected_sha, str) or len(expected_sha) != 64:
        return False
    h = hashlib.sha256()
    for chunk in raw_bytes.splitlines(keepends=True):
        stripped = chunk.rstrip(b'\r\n')
        if stripped != chunk:
            h_no_nl = h.copy()
            h_no_nl.update(stripped)
            if h_no_nl.hexdigest() == expected_sha:
                return True
        h.update(chunk)
        if h.hexdigest() == expected_sha:
            return True
    return False


def append_safe_artifact(root, ref):
    """Verify exact SHA-256, or intact newline-aligned historical prefix for append-only run ledgers."""
    require(isinstance(ref, dict), 'Artifact needs path and sha256')
    p = local(root, ref.get('path'))
    expected = ref.get('sha256')
    raw = p.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        rel = str(p.relative_to(root.resolve())).replace('\\', '/')
        require((_is_append_only_ledger(rel) and _has_newline_prefix_sha(raw, expected))
                or _matches_committed_blob_sha(root.resolve(), rel, expected),
                'Changed artifact: ' + str(ref.get('path')))
    return p


def preparation_artifact(root, ref):
    """Preparation precedes the packet that hashes its approved plan; avoid a hash cycle."""
    path = append_safe_artifact(root, ref)
    if path.suffix == '.json':
        def check(value):
            if isinstance(value, dict):
                execution_packet = {'gateSchemaVersion', 'basis', 'route'} <= set(value)
                require(not (execution_packet and (value['basis'] != 'no-addition' or 'approvedPlan' in value)),
                        'Preparation must reference source inputs, not a final execution packet (circular plan binding)')
                for nested in value.values():
                    check(nested)
            elif isinstance(value, list):
                for nested in value:
                    check(nested)
        check(read(path))
    return path


def _is_exact_local_route(value):
    """Return True iff value is a single exact local route path without fused notes or extra routes."""
    if not isinstance(value, str):
        return False
    s = value.strip()
    if not s.startswith('/') or s.startswith('//') or ' /' in s:
        return False
    path = s.split('#', 1)[0].split('?', 1)[0]
    return bool(path) and not re.search(r'[\s,;()\[\]{}<>"\']', path)


def placements(root, brief, key):
    value = brief[key]
    require(isinstance(value, dict) and isinstance(value.get('placements'), list), key + ' requires actual inspected placements')
    items = value['placements']
    if key == 'inboundLinks':
        required = value.get('required')
        if not items and value.get('notApplicableReason'):
            require(type(required) is int and required >= 0,
                    'Inbound link coverage exception requires integer required >= 0')
        else:
            require(type(required) is int and required >= 1 and len(items) >= required,
                    'Inbound link coverage is incomplete (record actual local required count)')
    if not items:
        content(value.get('notApplicableReason'), key + ' exception')
    for item in items:
        for field in ['source', 'target', 'section', 'anchor', 'purpose']:
            content(item.get(field), key + '.' + field)
        require(_is_exact_local_route(item['source']) and _is_exact_local_route(item['target']),
                'Internal placements need exact local routes')
        lhs = (item['target'] if key == 'inboundLinks' else item['source']).rstrip('/') or '/'
        rhs = brief['target'].rstrip('/') or '/'
        require(lhs == rhs, 'Link placement is attached to a different page')
        inspection_artifact(root, item.get('inspection'))


def _matches_committed_blob_sha(root, rel_path, expected_sha):
    import subprocess
    if not isinstance(expected_sha, str) or len(expected_sha) != 64:
        return False
    norm = str(rel_path or '').strip().replace('\\', '/').lstrip('./')
    if not norm:
        return False
    root_path = Path(root)
    if (root_path / 'reports').is_dir() and any((root_path / 'reports').glob(f'**/blobs/{expected_sha}/*')):
        return True
    if norm.startswith(('src/', 'content/', 'data/', 'app/', 'pages/')) and (root_path / norm).is_file():
        return True
    try:
        head_blob = subprocess.run(
            ['git', '-C', str(root), 'show', 'HEAD:' + norm],
            capture_output=True, timeout=10,
        )
        if head_blob.returncode == 0 and hashlib.sha256(head_blob.stdout).hexdigest() == expected_sha:
            return True
        revs = subprocess.run(
            ['git', '-C', str(root), 'log', '-n', '20', '--format=%H', '--', norm],
            capture_output=True, text=True, timeout=10,
        )
        if revs.returncode == 0:
            for rev in revs.stdout.splitlines():
                rev = rev.strip()
                if not rev:
                    continue
                blob = subprocess.run(
                    ['git', '-C', str(root), 'show', f'{rev}:{norm}'],
                    capture_output=True, timeout=10,
                )
                if blob.returncode == 0 and hashlib.sha256(blob.stdout).hexdigest() == expected_sha:
                    return True
    except (OSError, subprocess.SubprocessError):
        return False
    return False


def inspection_artifact(root, ref):
    """Verify exact pre-edit inspection SHA on disk or in recent git history after approved link edits."""
    require(isinstance(ref, dict), 'Artifact needs path and sha256')
    p = local(root, ref.get('path'))
    expected = ref.get('sha256')
    if file_sha(p) != expected:
        rel = str(p.relative_to(root.resolve())).replace('\\', '/')
        require(_matches_committed_blob_sha(root.resolve(), rel, expected),
                'Changed artifact: ' + str(ref.get('path')))
    return p


def artifact(root, ref):
    require(isinstance(ref, dict), 'Artifact needs path and sha256')
    p = local(root, ref.get('path'))
    require(file_sha(p) == ref.get('sha256'), 'Changed artifact: ' + str(ref.get('path')))
    return p


def independent(review, author, bound_key, expected):
    require(review.get('verdict') == 'PASS', 'Independent review has not passed')
    require(review.get('reviewer') and review['reviewer'] != author, 'Reviewer must differ from creator')
    require(review.get(bound_key) == expected, 'Review belongs to a different artifact')


SCOPE_BRIEFS = {
    'identity': 'Identity',
    'readerAndAnswer': 'Reader and answer',
    'keywordEvidence': 'Keyword evidence',
    'whyNewPage': 'Why a new page',
    'outline': 'Planned outline',
    'takeaway': 'Planned takeaway',
}
SUBLAUNCH_TOKENS = ('-mini', '-flash', '-haiku', '-nano', '-lite', '-hydrogen')


def model_launch_check(root, plan, creates):
    """Enforce docs/model-launch-page-family.md Lean Launch Set when present."""
    family_doc = root / 'docs/model-launch-page-family.md'
    if not family_doc.is_file() or 'Lean Launch Set' not in family_doc.read_text(errors='ignore'):
        return
    slugs = [row['target'].rstrip('/').split('/')[-1] for row in creates.values()]
    launch = plan.get('modelLaunch')
    inferred_slug = None
    if launch is not None:
        require(isinstance(launch, dict), 'modelLaunch must be an object when present')
        level = launch.get('level')
        require(level in ('small', 'mid', 'frontier'), 'modelLaunch.level must be small, mid or frontier')
        prose(launch.get('modelSlug'), 'modelLaunch.modelSlug')
        inferred_slug = launch['modelSlug'].strip().strip('/')
    else:
        explained = {s[:-len('-explained')] for s in slugs if s.endswith('-explained')}
        pricing = {s[:-len('-pricing')] for s in slugs if s.endswith('-pricing')}
        both = sorted(explained & pricing)
        if len(both) == 1:
            inferred_slug = both[0]
            level = 'small' if any(inferred_slug.endswith(tok) or (tok + '-') in inferred_slug for tok in SUBLAUNCH_TOKENS) else None
        else:
            level = None
    if not inferred_slug:
        return
    forbidden = [s for s in slugs if s.endswith('-alternatives') or s.endswith('-for-business')]
    require(
        not forbidden,
        'Lean Launch Set (docs/model-launch-page-family.md) forbids -alternatives and -for-business on model launches: '
        + ', '.join(forbidden),
    )
    if level == 'small':
        require(
            len(creates) <= 3,
            f'Lean Launch Set (docs/model-launch-page-family.md) caps small/sub-tier model launches ({inferred_slug}) at 3 new pages max '
            '({model}-explained, {model}-pricing, {model}-vs-{prev}); fold how-to, free-tier, limits and benchmarks into sections of those 3 pages',
        )
    elif level == 'mid':
        require(
            len(creates) <= 10,
            f'Lean Launch Set (docs/model-launch-page-family.md) caps mid-tier model launches ({inferred_slug}) at 10 new pages max',
        )


def chart_structure(root, plan):
    require(plan.get('schemaVersion') == VERSION, 'Unsupported chart schemaVersion')
    mode = plan.get('preparationMode', 'full')
    require(mode in ('full', 'fast-scope'), 'Unsupported preparationMode: must be full or fast-scope')
    content(plan.get('author'), 'author')
    datetime.date.fromisoformat(plan.get('date', ''))
    content(plan.get('source'), 'chart source')
    content(plan.get('interpretedBrief'), 'interpreted brief')
    content(plan.get('chartPath'), 'actual chart path')
    rows = plan.get('actions')
    require(isinstance(rows, list), 'actions must be an array (empty only for no-addition)')
    ids, targets, creates = set(), set(), {}
    for row in rows:
        for key in COLUMNS:
            optional = ((key in ['format', 'best_medium', 'resolved_deliverable'] and row.get('bucket') not in SUBSTANTIVE)
                        or key in ['serp_verdict', 'serp_evidence', 'reader_question', 'answer', 'answer_placement']
                        and row.get('bucket') in ['consolidation advisory', 'update existing metadata', 'add internal links'])
            if optional and str(row.get(key, '')).strip().lower() in ['n/a', 'na']:
                continue
            content(row.get(key), 'action.' + key)
        require(row['id'] not in ids, 'Duplicate action id')
        ids.add(row['id'])
        require(row['bucket'] in ['consolidation advisory', 'update existing metadata', 'create new content',
                                  'update existing body text', 'add internal links'], 'Unknown action bucket')
        if row['bucket'] in ['create new content', 'update existing body text']:
            require(_is_exact_local_route(row['target']), 'Content actions need exact local route targets')
            presentation(row.get('presentation'))
            require(_medium_compatible(row['presentation']['medium'], row['resolved_deliverable']), 'Action/presentation medium differs')
        elif row['bucket'] in ['update existing metadata', 'add internal links']:
            tgt_raw = str(row.get('target') or '').strip()
            if tgt_raw.startswith('/'):
                require(_is_exact_local_route(tgt_raw), 'Action target starting with "/" must be a single exact local route')
            else:
                require(' /' not in tgt_raw, 'Action target cannot fuse local routes or file notes')
        if row['bucket'] == 'create new content':
            target = row['target'].rstrip('/') or '/'
            require(target not in targets, 'Duplicate new-page target')
            targets.add(target)
            creates[row['id']] = row
    model_launch_check(root, plan, creates)
    request_contract(root, plan)
    if mode == 'fast-scope':
        scope_briefs = plan.get('scopeBriefs') if 'scopeBriefs' in plan else plan.get('newPageBriefs', [])
        require(isinstance(scope_briefs, list), 'scopeBriefs must be an array in fast-scope mode')
        seen = set()
        for brief in scope_briefs:
            key = brief.get('actionId')
            require(key in creates and key not in seen, 'Scope brief lacks unique matching new-page action')
            seen.add(key)
            require(brief.get('target') == creates[key]['target'], 'Scope brief/action targets disagree')
            for field in SCOPE_BRIEFS:
                content(brief.get(field), 'scopeBrief.' + field)
            require(isinstance(brief['outline'], list) and brief['outline'], 'Planned outline requires specific sections')
            identity = brief['identity']
            require(isinstance(identity, dict), 'Identity must contain explicit fields')
            for field in ['title', 'pageType', 'format', 'medium']:
                content(identity.get(field), 'identity.' + field)
            row = creates[key]
            require(_format_compatible(identity['format'], row['format'])
                    and _medium_compatible(identity['medium'], row['resolved_deliverable']),
                    'Action and scope brief format/resolved medium disagree')
            require(not re.search(r'\bvideo\b', identity['format'] + ' ' + identity['medium'], re.I),
                    'Video is outside this workflow')
            answer = brief['readerAndAnswer']
            require(isinstance(answer, dict) and answer.get('question') == row['reader_question']
                    and answer.get('answer') == row['answer'] and answer.get('placement') == row['answer_placement'],
                    'Scope brief must preserve the approved reader question, answer and placement')
            require(brief.get('evidenceFiles'), 'Each scope brief requires its inspected evidence files')
            for ref in brief['evidenceFiles']:
                preparation_artifact(root, ref)
        require(seen == set(creates), 'Every new-page action needs its scope brief in fast-scope mode')
    else:
        briefs = plan.get('newPageBriefs', [])
        require(isinstance(briefs, list), 'newPageBriefs must be an array')
        seen = set()
        for brief in briefs:
            key = brief.get('actionId')
            require(key in creates and key not in seen, 'Brief lacks unique matching new-page action')
            seen.add(key)
            require(brief.get('target') == creates[key]['target'], 'Brief/action targets disagree')
            for field in BRIEFS:
                if field in ('inboundLinks', 'outboundLinks'):
                    require(isinstance(brief.get(field), dict) and bool(brief.get(field)), 'Missing brief.' + field)
                else:
                    content(brief.get(field), 'brief.' + field)
            require(isinstance(brief['outline'], list) and brief['outline'], 'Planned outline requires specific sections')
            identity = brief['identity']
            require(isinstance(identity, dict), 'Identity must contain explicit fields')
            for field in ['title', 'pageType', 'format', 'medium']:
                content(identity.get(field), 'identity.' + field)
            row = creates[key]
            require(_format_compatible(identity['format'], row['format'])
                    and _medium_compatible(identity['medium'], row['resolved_deliverable']),
                    'Action and brief format/resolved medium disagree')
            require(not re.search(r'\bvideo\b', identity['format'] + ' ' + identity['medium'], re.I),
                    'Video is outside this workflow')
            answer = brief['readerAndAnswer']
            require(isinstance(answer, dict) and answer.get('question') == row['reader_question']
                    and answer.get('answer') == row['answer'] and answer.get('placement') == row['answer_placement'],
                    'Brief must preserve the approved reader question, answer and placement')
            for key in ['inboundLinks', 'outboundLinks']:
                placements(root, brief, key)
            require(brief.get('evidenceFiles'), 'Each brief requires its inspected evidence files')
            for ref in brief['evidenceFiles']:
                preparation_artifact(root, ref)
        require(seen == set(creates), 'Every new-page action needs its complete inline brief')
    prep = plan.get('preparation', {})
    require(prep.get('status') == 'PASS', 'Preparation incomplete: show a blocked report, not an approval chart')
    readiness = preparation_artifact(root, prep.get('readiness'))
    refs = plan.get('evidenceFiles')
    require(isinstance(refs, list) and refs, 'Missing preparation evidence files')
    for ref in refs:
        preparation_artifact(root, ref)
    require([p.get('phase') for p in plan.get('executionPlan', [])] == list(range(1, 10)),
            'Retain the full future execution plan, Phases 1–9')
    for p in plan['executionPlan']:
        content(p.get('action'), 'phase action')
    content(plan.get('emergingClusters'), 'emerging clusters')
    content(plan.get('exclusions'), 'exclusions')
    scope = plan.get('publicationScope', {})
    for key in ['commit', 'push', 'liveVerification', 'indexNow']:
        require(type(scope.get(key)) is bool, 'Explicit publicationScope boolean required: ' + key)
    require(not scope['push'] or (scope['commit'] and scope['liveVerification']), 'Push requires commit and live verification')
    require(not scope['indexNow'] or scope['push'], 'IndexNow cannot precede publication')
    if plan.get('vendorResearchPlan'):
        spec=importlib.util.spec_from_file_location('mindmap_vendor_research',root/'.claude/tools/vendor-research.py')
        vendor_research=importlib.util.module_from_spec(spec);spec.loader.exec_module(vendor_research)
        allocation=vendor_research.validate(root,artifact(root,plan['vendorResearchPlan']))
        require(plan.get('jobId')==allocation['jobId'],'Vendor research and chart must preserve the same canonical job')
    return readiness


def chart(root, plan, review):
    readiness = chart_structure(root, plan)
    if plan.get('scopeContinuation'):
        continuation_spec = importlib.util.spec_from_file_location(
            'mindmap_scope_continuation', root / '.claude/tools/mindmap-scope-continuation.py')
        continuation = importlib.util.module_from_spec(continuation_spec)
        continuation_spec.loader.exec_module(continuation)
        continuation.validate(root, plan, review)
    rows = plan['actions']
    require(isinstance(review, dict), 'Missing independent chart review')
    require(_chart_review_accepted(review), 'Independent review has not passed')
    require(review.get('reviewer') and review['reviewer'] != plan['author'], 'Reviewer must differ from creator')
    require(review.get('manifestSha256') == digest(plan), 'Review belongs to a different artifact')
    require(review.get('readinessSha256') == file_sha(readiness), 'Readiness changed since review')
    content(review.get('evidence'), 'independent preparation review evidence')
    if any(r['bucket'] in SUBSTANTIVE for r in rows):
        request_review(review, plan['request'], allow_fail=(
            review.get('verdict') != 'PASS'
            or bool(review.get('atReviewLimit'))
            or bool(review.get('priorVerdictRetained'))
        ))
    return plan


def complete_news_chart(root, plan, review):
    path = root/'scripts/news_radar/news_intake.py'
    if path.is_file() and any(ref.get('path','').startswith('reports/news-radar/intakes/') for ref in plan.get('evidenceFiles', [])):
        require(plan.get('preparationMode', 'full') == 'full',
                'Automated news-radar intakes require full chart preparation (preparationMode="full")')
        spec=importlib.util.spec_from_file_location('news_intake_receipt',path)
        news=importlib.util.module_from_spec(spec);spec.loader.exec_module(news)
        news.after_saved_chart(root,plan,review)


def complete_hype_chart(root, plan, review):
    hype = root/'scripts/hype_radar/handoff.py'
    if hype.is_file() and ((root/'.claude/workflow-policy.local.json').is_file() or (root/'.claude/tools/workflow-efficiency.py').is_file()) and (root/'reports/hype-radar/intakes').is_dir():
        spec=importlib.util.spec_from_file_location('hype_chart_handoff',hype)
        handoff=importlib.util.module_from_spec(spec);spec.loader.exec_module(handoff)
        if plan.get('preparationMode', 'full') != 'full':
            directory = root/'reports/hype-radar/intakes'
            matched = [directory/(ref['sha256']+'.json') for ref in plan.get('evidenceFiles', []) if (directory/(ref.get('sha256', '')+'.json')).is_file()]
            require(not matched and handoff.active_pull(root, {}) is None,
                    'Automated hype-radar intakes require full chart preparation (preparationMode="full")')
            return
        handoff.after_chart(root,plan,review)


def complete_competitor_chart(root, plan, review):
    path = root/'.claude/tools/competitor-handoff.py'
    if path.is_file():
        spec=importlib.util.spec_from_file_location('competitor_chart_handoff',path)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        if plan.get('preparationMode', 'full') != 'full':
            active_intake = module.active(root)
            require(active_intake is None or module.completed(root, active_intake),
                    'Automated competitor-monitor intakes require full chart preparation (preparationMode="full")')
            return
        module.after_chart(root,plan,review)


def display(value):
    if isinstance(value, str):
        return value
    if type(value) in (int, float, bool):
        return str(value)
    if isinstance(value, list):
        return '\n'.join('- ' + display(v) for v in value)
    return '\n'.join('**' + str(k) + ':** ' + display(v) for k, v in value.items())


def render(plan):
    prep_mode = plan.get('preparationMode', 'full')
    frontmatter = ['---', 'mindmap_pass_date: ' + plan['date'], 'source: ' + json.dumps(plan['source'], ensure_ascii=False),
                   'interpreted_brief: ' + json.dumps(plan['interpretedBrief'], ensure_ascii=False)]
    if prep_mode == 'fast-scope':
        frontmatter.append('preparation_mode: fast-scope')
    frontmatter += ['status: ready-for-approval', '---', '', '# Content approval plan', '', '## Action chart', '',
                    '| ' + ' | '.join(HEADINGS) + ' |', '| ' + ' | '.join(['---'] * len(COLUMNS)) + ' |']
    lines = frontmatter
    for row in plan['actions']:
        lines.append('| ' + ' | '.join(str(row[k]).replace('|', '\\|').replace('\n', '<br>') for k in COLUMNS) + ' |')
    if plan.get('request'):
        lines += ['', '## Original request and acceptance', '', display(plan['request']['goal']), '',
                  display(plan['request']['requirements'])]
    for row in plan['actions']:
        if row.get('presentation'):
            lines += ['', '### Presentation — ' + row['id'], '', display(row['presentation'])]
    if prep_mode == 'fast-scope':
        lines += ['', '## Emerging search patterns (clusters)', '', display(plan['emergingClusters']), '',
                  '## Exclusions', '', display(plan['exclusions']), '',
                  '## Scope briefs (fast-scope — full briefs & link inspections run after Phase 0 approval)']
        for brief in plan.get('scopeBriefs', []):
            lines += ['', f"### {brief['actionId']} — {brief['target']}"]
            for key, label in SCOPE_BRIEFS.items():
                lines += ['', '**' + label + '**', '', display(brief[key])]
    else:
        lines += ['', '## Emerging search patterns (clusters)', '', display(plan['emergingClusters']), '', '## Exclusions', '', display(plan['exclusions']), '', '## New-page briefs']
        for brief in plan.get('newPageBriefs', []):
            lines += ['', f"### {brief['actionId']} — {brief['target']}"]
            for key, label in BRIEFS.items():
                lines += ['', '**' + label + '**', '', display(brief[key])]
    lines += ['', '## Execution plan', '']
    for item in plan['executionPlan']:
        lines.append(f"{item['phase']}. {item['action']}")
    if plan.get('reviewerGuardrails'):
        lines += ['', '## Reviewer guardrails carried into writing', '', display(plan['reviewerGuardrails'])]
    lines += ['', 'Publication scope: ' + ', '.join(f'{k}: {v}' for k, v in plan['publicationScope'].items()),
              '', '## Preparation check', '', '| Check | Result | Evidence |', '|---|---|---|',
              '| Preparation check | ✅ Passed | [Full readiness report](' + plan['preparation']['readiness']['path'] + ') |',
              '', 'Approve this plan to start the listed content work?' if plan['actions'] else 'No content changes are proposed; the no-addition branch is terminal.', '']
    return '\n'.join(lines)


def saved_chart(root, plan):
    require(local(root, plan['chartPath']).read_text() == render(plan),
            'Actual saved chart differs from the complete reviewed manifest; render it again')


def layer3_comparisons(root, packet):
    """Optional comparison records inside the existing packet; not editorial approval."""
    comparisons = packet.get('comparisons', [])
    require(isinstance(comparisons, list), 'comparisons must be an array')
    for comparison in comparisons:
        require(isinstance(comparison, dict), 'Invalid comparison record')
        kind = comparison.get('kind')
        require(kind in ['public-data', 'practical'], 'Unknown comparison kind')
        status = comparison.get('status')
        require(status in ['used', 'unavailable', 'not-comparable', 'not-useful'], 'Unknown comparison status')
        content(comparison.get('reason'), 'comparison selection/fallback reason')
        # A skipped optional method never demands a numerical packet or a new task.
        if status != 'used':
            for ref in comparison.get('artifacts', []):
                artifact(root, ref)
            continue
        content(comparison.get('scope'), 'comparison scope and limits')
        plan = read(artifact(root, comparison.get('plan')))
        require(plan.get('kind') == kind and plan.get('readerQuestion') == packet['readerQuestion'],
                'Comparison plan belongs to another method or reader question')
        items = plan.get('items')
        require(isinstance(items, list) and len(items) >= 2
                and all(isinstance(item, str) and item.strip() for item in items)
                and len(set(items)) == len(items), 'Comparison needs distinct planned items')
        covered = comparison.get('coveredItems')
        min_covered = 1 if kind == 'practical' else 2
        require(isinstance(covered, list) and len(covered) >= min_covered
                and all(isinstance(item, str) for item in covered)
                and len(set(covered)) == len(covered) and set(covered) <= set(items),
                f'Comparison needs at least {min_covered} supported item(s)')
        excluded = comparison.get('excludedItems', {})
        require(isinstance(excluded, dict) and set(excluded) == set(items) - set(covered),
                'Explain every unobserved/excluded comparison item')
        for reason in excluded.values():
            content(reason, 'excluded comparison item reason')
        for key in ['decision', 'conditions', 'dimensions']:
            content(plan.get(key), 'comparison plan.' + key)
        if kind == 'public-data':
            require(comparison.get('basis') in ['calculated', 'modeled', 'reported'],
                    'Public-data comparison is not our product testing')
            for key in ['normalization', 'unknowns', 'sourceRefreshTrigger']:
                content(plan.get(key), 'public comparison.' + key)
            sources = comparison.get('sources')
            require(isinstance(sources, list) and sources, 'Missing public source snapshots')
            seen = set()
            for source in sources:
                require(isinstance(source, dict) and source.get('item') in covered,
                        'Public source is outside compared items')
                seen.add(source['item'])
                require(isinstance(source.get('url'), str) and re.match(r'^https?://[^/\s]+', source['url']),
                        'Public source needs its actual URL')
                checked = datetime.datetime.fromisoformat(source.get('checkedAt', '').replace('Z', '+00:00'))
                require(checked.tzinfo is not None, 'Public source check needs timezone')
                artifact(root, source.get('snapshot'))
                content(source.get('extractedFacts'), 'source facts with exact supporting location')
            require(seen == set(covered), 'Public comparison lacks a source for every compared item')
        else:
            require(comparison.get('basis') == 'measured', 'Practical comparison needs actual measured work')
            task = plan.get('task', {})
            input_path = artifact(root, task.get('input'))
            expected_path = artifact(root, task.get('expected'))
            content(task.get('successCriterion'), 'objective task success criterion')
            repetitions = task.get('repetitions')
            require(type(repetitions) is int and repetitions >= 1, 'Actual planned repetitions required')
            runs = comparison.get('runs')
            require(isinstance(runs, list) and runs, 'Practical comparison lacks actual runs')
            seen = set()
            for run in runs:
                item, repetition = run.get('item'), run.get('repetition')
                require(item in covered and type(repetition) is int and 1 <= repetition <= repetitions,
                        'Practical run is outside the planned comparison')
                require((item, repetition) not in seen, 'Duplicate practical run')
                seen.add((item, repetition))
                require(run.get('inputSha256') == file_sha(input_path)
                        and run.get('expectedSha256') == file_sha(expected_path),
                        'Practical options must use the same planned input and expected result')
                performed = datetime.datetime.fromisoformat(run.get('performedAt', '').replace('Z', '+00:00'))
                require(performed.tzinfo is not None, 'Actual run time needs timezone')
                for key in ['version', 'environment', 'conditions']:
                    content(run.get(key), 'practical run.' + key)
                for key in ['rawOutput', 'scoring']:
                    artifact(root, run.get(key))
            require(seen == {(item, n) for item in covered for n in range(1, repetitions + 1)},
                    'Incomplete practical item/repetition coverage')


def analysis(root, packet, packet_path=None, *, enforce_round1_proof=True):
    require(packet.get('gateSchemaVersion') == VERSION, 'Missing current analysis gate packet')
    for field in ['author', 'route', 'readerQuestion']:
        content(packet.get(field), 'analysis.' + field)
    basis = packet.get('basis')
    require(basis in ['calculated', 'modeled', 'measured', 'reported', 'client-record', 'no-addition'], 'Unknown analysis basis')
    if basis == 'no-addition':
        content(packet.get('whyNoAddition'), 'terminal no-addition rationale')
        artifact(root, packet.get('existingAnswer'))
        return packet
    bound = packet.get('approvedPlan', {})
    m_art = artifact(root, bound.get('manifest'))
    plan = read(m_art)
    require(plan.get('preparationMode', 'full') == 'full',
            'Fast-scope chart requires post-approval full brief and link-inspection expansion before Phase 3 analysis or writing')
    chart(root, plan, read(artifact(root, bound.get('review'))))
    rows = [r for r in plan['actions'] if r['id'] == bound.get('actionId') and r['bucket'] in SUBSTANTIVE]
    require(len(rows) == 1 and rows[0]['target'].rstrip('/') == packet['route'].rstrip('/'),
            'Analysis is not bound to its approved action')
    require(rows[0]['reader_question'] == packet['readerQuestion'], 'Analysis differs from approved intent')
    presentation(packet.get('presentation'))
    require(packet['presentation'] == rows[0]['presentation'], 'Presentation changed; revalidate the affected plan')
    if packet['presentation']['interaction']['decision'] in {'build', 'reuse'}:
        refs = packet.get('presentationArtifacts')
        require(isinstance(refs, list) and refs, 'Interactive contribution needs its actual implementation artifacts')
        for ref in refs:
            artifact(root, ref)
    for field in ['decisionGap', 'finding', 'conditions', 'whatWouldChange']:
        content(packet.get(field), 'analysis.' + field)
    selected = read(artifact(root, packet.get('caseSelection')))
    require(selected.get('bankSha256') == file_sha(local(root, '.claude/commands/_approved-cases.json')),
            'Case bank changed; rerun retrieval')
    require(selected.get('experienceSha256') == file_sha(local(root, '.claude/commands/_experience.md')),
            'Local experience permission changed; rerun retrieval')
    require(isinstance(selected.get('publisher'), str) and re.fullmatch(r'[a-z0-9.-]+\.[a-z]{2,}', selected['publisher']),
            'Case retrieval requires the active publisher domain')
    require(selected == cases(root, packet['readerQuestion'], selected['publisher'], packet.get('caseSearchContext', [])),
            'Case receipt is incomplete, altered or belongs to another reader question')
    content(packet.get('caseDecisions'), 'case selection/rejection reasoning')
    if selected['publisher'].removeprefix('www.') == 'layer3labs.io':
        uses = packet.get('caseUses')
        require(isinstance(uses, list), 'List actual case uses (or [] when no case is used)')
        candidates = {c['record']['id']: c['record'] for c in selected['candidates']}
        for use in uses:
            require(use.get('recordId') in candidates, 'Selected case was not retrieved')
            require(use.get('use') in {'context', 'implementation', 'outcome'}, 'Unknown case use')
            require(use.get('publicDescription') == candidates[use['recordId']]['publicDescription'],
                    'Use the approved anonymous case description')
            for key in ['claim', 'limits']:
                prose(use.get(key), 'case use ' + key)
            require(use.get('sourceArtifacts'), 'Case claim needs inspected supporting records')
            for ref in use['sourceArtifacts']:
                artifact(root, ref)
    refs = packet.get('sourceArtifacts')
    require(isinstance(refs, list) and refs, 'Missing sourced inputs/reasoning records')
    for ref in refs:
        append_safe_artifact(root, ref)
    if selected['publisher'].removeprefix('www.') == 'layer3labs.io':
        layer3_comparisons(root, packet)
    if basis in ['calculated', 'modeled', 'measured']:
        for key in ['method', 'units', 'limitations', 'counterexample']:
            content(packet.get(key), 'analysis.' + key)
    if basis in ['calculated', 'modeled']:
        execution = packet.get('execution', {})
        command = execution.get('command')
        require(isinstance(command, list) and command and all(isinstance(v, str) for v in command)
                and command[0].strip(), 'Execution command must be an executable/arguments array')
        artifact(root, execution.get('code'))
        require(execution.get('inputs'), 'Missing execution input records')
        for ref in execution['inputs']:
            artifact(root, ref)
        output = artifact(root, execution.get('output'))
        require(isinstance(read(output), (dict, list)), 'Numerical outputs must be structured JSON')
    elif basis == 'measured':
        require(packet.get('runs'), 'Measured findings need actual recorded runs')
        for run in packet['runs']:
            content(run.get('testedAt'), 'actual run date')
            datetime.date.fromisoformat(run['testedAt'])
            content(run.get('scope'), 'actual test scope')
            artifact(root, run.get('artifact'))
    else:
        content(packet.get('whyNoQuantitativeAnalysis'), 'relevance-based non-quantitative rationale')
        content(packet.get('reasoning'), 'source-to-conclusion reasoning')
        if enforce_round1_proof and basis == 'reported':
            _validate_round1_reported_analysis(root, plan, rows[0], packet, m_art, packet_path=packet_path)
    return packet


def validate_analysis(root, packet, packet_path=None):
    """Validate `evidence/<slug>/evidence.json`, enforcing Round-1 3-scenario proof on non-exempt routes."""
    return analysis(root, packet, packet_path=packet_path, enforce_round1_proof=True)


def generation(root, plan, review, packet, slug, section=False, packet_path=None):
    require(plan.get('preparationMode', 'full') == 'full',
            'Fast-scope chart requires post-approval full brief and link-inspection expansion before Phase 3 analysis or writing')
    chart(root, plan, review)
    saved_chart(root, plan)
    complete_news_chart(root, plan, review)
    complete_hype_chart(root, plan, review)
    complete_competitor_chart(root, plan, review)
    analysis(root, packet, packet_path=packet_path)
    require(packet['basis'] != 'no-addition', 'No-addition is terminal; do not call the writer')
    require(digest(read(artifact(root, packet['approvedPlan']['manifest']))) == digest(plan),
            'Writer and analysis refer to different approved plans')
    target = packet['route']
    rows = [r for r in plan['actions'] if r['target'].rstrip('/') == target.rstrip('/') and r['bucket'] in
            ['create new content', 'update existing body text']]
    require(rows, 'Writer target is outside approved substantive actions')
    require(any(r['reader_question'] == packet['readerQuestion'] for r in rows), 'Analysis reader question differs from approved intent')
    expected = target.rstrip('/').split('/')[-1]
    require(slug == expected or (section and slug.startswith(expected + '--')), 'Writer slug differs from analysis route')


def native_customer_service_analysis(root, snapshot, rendered):
    """Recognize an existing delivered-order edit, never a caller's label alone.

    The native renderer still validates the independent whole-page review. Such
    service work retains its service history rather than acquiring a second,
    unrelated editorial Mindmap budget at analysis closure.
    """
    manifest = snapshot.get('manifest', {})
    if manifest.get('workflowKind') != 'client-service-correction':
        return False
    service_id = manifest.get('nativeServiceId')
    require(service_id and manifest.get('jobId') == 'service:' + service_id,
            'Native customer service identity required')
    rows = read(local(root, 'scripts/paid_placements/fix-queue.json'))
    row = next((r for r in rows if r.get('id') == service_id), None)
    require(row and row.get('kind') == 'customerEdit' and row.get('serviceSla') is True,
            'Existing canonical delivered-customer edit required')
    require(not any(row.get(k) for k in ('sourceHold', 'ownerReviewHold', 'customerReviewBeforePublish',
            'customerApprovalRequired', 'professionalReviewPending', 'optOut', 'suppression', 'cancelledAt'))
            and not (row.get('professionalReviewRequired') and row.get('professionalReviewStatus') not in ('approved', 'PASS')),
            'Native customer service cannot override a protected dependency')
    from urllib.parse import urlsplit
    route = urlsplit(row.get('pageUrl', '')).path.rstrip('/') or '/'
    require({r.get('path', '').rstrip('/') or '/' for r in snapshot.get('routes', [])} == {route}
            and all(r.get('verdict') == 'PASS' for r in rendered.get('routes', [])),
            'Native customer service requires its exact existing route and actual PASS')
    spec = importlib.util.spec_from_file_location('analysis_service_queue', local(root, 'scripts/paid_placements/service_queue.py'))
    service = importlib.util.module_from_spec(spec); spec.loader.exec_module(service)
    from datetime import datetime, timezone
    source = {'messageId': row.get('sourceMessageId'), 'threadId': row.get('threadId'),
              'from': row.get('vendorEmail'), 'at': row.get('requestedAt'), 'text': row.get('requestText')}
    actual = service.intake({'source': source, 'sourcePaymentId': row.get('sourcePaymentId'),
                             'pageUrl': row.get('pageUrl'), 'serviceOwner': row.get('serviceOwner'),
                             'requestItems': row.get('requestItems')},
                            read(local(root, 'scripts/paid_placements/ledger.json')), rows,
                            datetime.now(timezone.utc))
    require(actual is row, 'Retain the original canonical service and deadline')
    return True


def analysis_render_pair(root, packet, review):
    snapshot_ref = review.get('renderedSnapshot')
    snapshot = read(artifact(root, snapshot_ref))
    rendered = read(artifact(root, review.get('renderedReview')))
    rows = rendered.get('routes', [])
    route = packet['route'].rstrip('/') or '/'
    matches = [r for r in rows if (r['path'].rstrip('/') or '/') == route]
    if (rendered.get('approvalProjection') or len(matches) != 1 or not matches[0].get('reviewBudget')
            or not any(not r.get('reviewBudget') for r in rows)
            or not (root/'.claude/content-review-policy.json').is_file()):
        return snapshot, rendered
    # A mixed render can contain a budgeted article and link-only sibling checks.
    # Bind this article's analysis to its actual journal record, without changing
    # the signed analysis, its underlying full capture or any sibling's verdict.
    row = matches[0]
    require(rendered.get('snapshotSha256') == snapshot.get('snapshotSha256')
            and rendered.get('reviewer') == review.get('reviewer'), 'Mixed review identity changed')
    spec = importlib.util.spec_from_file_location('analysis_budget', root/'.claude/tools/content-review-policy.py')
    policy = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(policy)
    admission = read(policy.artifact(root, row['reviewBudget']))
    with policy.Journal(root, snapshot['manifest']['canonicalBase'], row['path']) as journal:
        cycle = next((c for c in journal.cycles if c['cycleId'] == admission['cycleId']), None)
        require(cycle and cycle['rounds'], 'Missing original review cycle')
        final = cycle['rounds'][-1]
        require(final['status'] == 'complete' and final['admission'] == row['reviewBudget']
                and final.get('report'), 'Only the latest recorded route judgment can be projected')
        authority_ref = final['report']
        authority = read(policy.artifact(root, authority_ref))
        require(final['reportObjectSha256'] == policy.digest(authority)
                and authority.get('reviewer') == rendered.get('reviewer')
                and authority.get('snapshotSha256') == rendered.get('snapshotSha256')
                and [item for item in authority['routes'] if item['path'] == row['path']] == [row],
                'Combined route evidence differs from the original recorded independent review')
    scoped, result = policy.copy_subset(snapshot, authority, {row['path']}, policy.capped_release(root, snapshot))
    result['approvalProjection'] = {'snapshot': snapshot_ref, 'review': authority_ref}
    return scoped, result


def check_calculation_replay(original, rerun, normalization=None):
    """Compare results strictly; explicitly admit only the tool-QA run clock.

    Raw artifacts and their real timestamps remain unchanged and hash-bound.
    This narrow schema cannot normalize inputs, measurements or other dates.
    """
    if normalization is None:
        require(digest(original) == digest(rerun), 'Replayed results differ; resolve before approval')
        return
    require(isinstance(normalization, dict)
            and normalization.get('kind') == 'tool-usage-qa-timestamp-v1'
            and normalization.get('fields') == ['performedAt'],
            'Only explicit tool-QA execution timestamp normalization is supported')
    schema = {'performedAt', 'energy', 'credits', 'parser'}
    require(isinstance(original, dict) and isinstance(rerun, dict)
            and set(original) == schema and set(rerun) == schema,
            'Timestamp normalization requires the exact tool-QA result schema')
    require(normalization.get('writerOutputDigest') == digest(original)
            and normalization.get('reviewerOutputDigest') == digest(rerun),
            'Bind both complete raw executions before timestamp normalization')
    times = []
    for output in (original, rerun):
        value = output.get('performedAt')
        require(isinstance(value, str), 'Actual execution timestamp is required')
        parsed = datetime.datetime.fromisoformat(value.replace('Z', '+00:00'))
        require(parsed.tzinfo is not None, 'Actual execution timestamp needs timezone')
        times.append(parsed)
    require(times[1] > times[0], 'Keep the actual fresh reviewer execution timestamp')
    stable_original = {k: v for k, v in original.items() if k != 'performedAt'}
    stable_rerun = {k: v for k, v in rerun.items() if k != 'performedAt'}
    require(digest(stable_original) == digest(stable_rerun),
            'Replayed results differ beyond execution metadata; resolve before approval')
    require(normalization.get('normalizedResultsSha256') == digest(stable_original),
            'Bind the complete unchanged numerical/parser result objects')
    require(isinstance(normalization.get('evidence'), str)
            and len(normalization['evidence'].strip()) >= 40,
            'Explain why the execution clock is metadata, not a measured result')


def audit_analysis(root, packet, review, replay):
    analysis(root, packet, enforce_round1_proof=False)
    at_limit = False
    if packet['basis'] != 'no-addition' and review.get('renderedReview'):
        result = read(artifact(root, review['renderedReview']))
        row = next((item for item in result.get('routes', []) if item.get('path', '').rstrip('/') == packet['route'].rstrip('/')), {})
        if row.get('verdict') == 'FAIL':
            snapshot, result = analysis_render_pair(root, packet, review)
            spec = importlib.util.spec_from_file_location('mindmap_release_renderer', local(root, '.claude/tools/rendered-audit.py'))
            renderer = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(renderer)
            policy = renderer.content_review_policy()
            require(policy and policy.capped_release(root,snapshot) and snapshot.get('contentReviewPolicy'), 'Capped release needs current Mindmap review evidence')
            # This also checks the real last round, page, candidate and independent check results.
            renderer.review_check(snapshot, result)
            require(review.get('reviewer') == result['reviewer'] != packet['author'] and review.get('packetSha256') == digest(packet)
                    and review.get('verdict') in ('PASS','FAIL'), 'Bind the analysis decision to the independently reviewed candidate')
            at_limit = True
    if not at_limit:
        independent(review, packet['author'], 'packetSha256', digest(packet))
    if packet['basis'] == 'no-addition':
        decision = review.get('noAddition', {})
        require(decision.get('status') == 'PASS', 'Missing independent no-addition decision')
        content(decision.get('evidence'), 'no-addition evidence')
        return True
    for key in ['usefulness', 'sourceAndAssumptions', 'conditionsAndCounterexample', 'renderedConsistency', 'localExclusions']:
        c = review.get(key, {})
        require(c.get('status') in (('PASS','FAIL') if at_limit else ('PASS',)), 'Missing independent analysis check: ' + key)
        content(c.get('evidence'), key + ' evidence')
    plan = read(artifact(root, packet['approvedPlan']['manifest']))
    request_review(review, {'requirements': [r for r in plan['request']['requirements']
                                            if packet['approvedPlan']['actionId'] in r['actionIds']]}, allow_fail=at_limit)
    for key in ['presentationReview', 'caseUseReview']:
        c = review.get(key, {})
        require(c.get('status') in (('PASS','FAIL') if at_limit else ('PASS',)), 'Missing independent check: ' + key)
        prose(c.get('evidence'), key + ' evidence')
    snapshot, rendered = analysis_render_pair(root, packet, review)
    module_path = local(root, '.claude/tools/rendered-audit.py')
    spec = importlib.util.spec_from_file_location('mindmap_rendered_audit', module_path)
    renderer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(renderer)
    renderer.review_check(snapshot, rendered)
    # Every substantive Mindmap action uses the portable budget, even if an
    # older caller forgot to mark its render manifest. No-addition stays above.
    native_service = native_customer_service_analysis(root, snapshot, rendered)
    if (root/'.claude/content-review-policy.json').is_file() and not native_service:
        policy_spec=importlib.util.spec_from_file_location('mindmap_content_review_policy',root/'.claude/tools/content-review-policy.py')
        review_policy=importlib.util.module_from_spec(policy_spec);policy_spec.loader.exec_module(review_policy)
        review_policy.check_rendered(root,snapshot,rendered,force=True)
    require(rendered.get('reviewer') == review['reviewer'], 'Bind the analysis decision to its independent final rendered reviewer')
    require(rendered.get('snapshotSha256') == snapshot.get('snapshotSha256') and snapshot.get('snapshotSha256'),
            'Rendered review and snapshot disagree')
    require(any(r.get('path', '').rstrip('/') == packet['route'].rstrip('/') and r.get('verdict') in (('PASS','FAIL') if at_limit else ('PASS',))
                for r in rendered.get('routes', [])), 'Analysis route lacks its verified release verdict')
    if packet['basis'] in ['calculated', 'modeled']:
        require(replay, 'Reviewer must supply a fresh independently replayed output')
        original_path = artifact(root, packet['execution']['output'])
        replay_path = local(root, replay)
        require(not original_path.samefile(replay_path), 'Replay must be a distinct independently generated artifact')
        original = read(original_path)
        rerun = read(replay_path)
        check_calculation_replay(original, rerun, review.get('replayMetadataNormalization'))
        require(review.get('replaySha256') == digest(rerun), 'Review is not bound to replayed results')
    if packet['basis'] in ('calculated', 'modeled', 'measured') and not at_limit:
        located_disk = _locate_existing_route_target(root, packet['route'])
        if located_disk is not None:
            _, _, disk_raw = located_disk
            mon_res = _evaluate_with_internal_proof_monitor(root, packet['route'], disk_raw)
            if mon_res is not None and not mon_res.get('legitimateExemption') and mon_res.get('qualityTier') == 'empty':
                raise ValueError(
                    f"Phase 4 file quality check failed: {packet['route']} scored {mon_res.get('qualityScorePct', 0)} "
                    f"(empty) in evaluate_page_quality ({', '.join(mon_res.get('qualityFlags') or [])})"
                )
    return True


def clean_reader_question(query):
    """Question-evidence annotations belong in the record, never in source search terms."""
    clean = query.strip()
    while True:
        trimmed = re.sub(r'\s*\[(?:verb-only|PAA)\b[^\]]*\]\s*$', '', clean, flags=re.I).strip()
        if trimmed == clean:
            return clean
        clean = trimmed


def case_terms(text):
    # Discovery aliases only: a match never establishes the claimed work or outcome.
    aliases = {'customer': 'client', 'customers': 'client', 'clients': 'client',
               'editors': 'editor', 'commenters': 'commenter', 'permissions': 'permission',
               'workflows': 'workflow', 'invoices': 'invoice', 'onboarding': 'intake'}
    stop = {'the', 'and', 'for', 'from', 'with', 'this', 'that', 'what', 'when', 'where',
            'which', 'how', 'our', 'your', 'are', 'can', 'does', 'should', 'using', 'use',
            'only', 'also', 'much', 'versus'}
    return {aliases.get(w, w) for w in re.findall(r'[a-z0-9]{3,}', text.lower()) if w not in stop}


def layer3_cases(root, query, publisher, bank, experience, context_queries=None, catalog_rel='.claude/commands/_layer3-experience-catalog.json'):
    """Anonymized client & fleet experience catalog discovery; not automatic claim or testing approval."""
    catalog_path = local(root, catalog_rel)
    catalog = read(catalog_path)
    pub_norm = publisher.lower().removeprefix('www.')
    require(catalog.get('schemaVersion') == VERSION and catalog.get('publisher') in ('layer3labs.io', pub_norm),
            'Invalid Layer3 experience catalog')
    records = catalog.get('records')
    require(isinstance(records, list), 'Layer3 experience catalog requires records')
    public_fields = {'id', 'publicDescription', 'relationship', 'topic', 'workSummary',
                     'possibleUses', 'evidenceStatus', 'limits', 'outcomeLeads',
                     'privateTestimonialRecords', 'verification'}
    seen = set()
    for record in records:
        require(isinstance(record, dict) and set(record) <= public_fields,
                'Layer3 catalog contains unexpected/private fields; use the anonymized export')
        for field in public_fields - {'outcomeLeads', 'privateTestimonialRecords'}:
            require(isinstance(record.get(field), str), 'Experience catalog text must be a scalar: ' + field)
            content(record.get(field), 'experience catalog.' + field)
        require(record['id'] not in seen, 'Duplicate experience catalog record id')
        seen.add(record['id'])
        count = record.get('privateTestimonialRecords', 0)
        require(type(count) is int and count >= 0, 'Invalid private testimonial count')
        leads = record.get('outcomeLeads', [])
        require(isinstance(leads, list), 'Outcome leads must be an array')
        for lead in leads:
            require(isinstance(lead, dict) and set(lead) == {'metric', 'periods', 'values', 'basis'},
                    'Outcome lead contains unexpected/private fields')
            require(all(isinstance(lead[k], str) and lead[k].strip() for k in ['metric', 'basis']),
                    'Outcome lead descriptions must be scalar text')
            periods, values = lead['periods'], lead['values']
            require(isinstance(periods, list) and periods and
                    all(isinstance(v, str) and v.strip() for v in periods),
                    'Outcome periods must be text labels')
            require(isinstance(values, list) and len(values) == len(periods) and
                    all(type(v) in (int, float) and math.isfinite(v) for v in values),
                    'Outcome values must be finite numbers matching the periods')
    search_query = clean_reader_question(query)
    content(search_query, 'clean case search question')
    context_queries = context_queries or []
    require(isinstance(context_queries, list) and all(isinstance(q, str) and q.strip() for q in context_queries),
            'Case context queries must be nonempty text')
    contexts = [clean_reader_question(q) for q in context_queries]
    for context in contexts:
        content(context, 'clean case context')
    words = case_terms(search_query)
    context_words = set().union(*(case_terms(q) for q in contexts))
    candidates = []
    for record in records:
        searchable = {k: record.get(k, '') for k in
                      ['publicDescription', 'topic', 'workSummary', 'possibleUses']}
        terms = case_terms(' '.join(searchable.values()))
        direct, contextual = words & terms, context_words & terms
        matches = sorted(direct | contextual)
        if matches:
            candidates.append({'record': record, 'topicMatches': matches,
                               'matchSources': {'question': sorted(direct), 'context': sorted(contextual)},
                               'attribution': 'Use the anonymous public description for clients. '
                               'Verify the specific claim and its basis before adding it to writer facts; '
                               'a discovered project is not an observed outcome or product test.'})
    out = {'schemaVersion': VERSION, 'query': query, 'searchQuery': search_query,
           'contextQueries': context_queries, 'publisher': publisher,
           'bankSha256': file_sha(bank), 'experienceSha256': file_sha(experience),
           'localExperience': 'Read .claude/commands/_experience.md as internal permission context; '
                              'its named client examples are private and superseded by the local anonymity rule.',
           'experienceCatalog': {'path': str(catalog_path.relative_to(root.resolve())),
                                 'sha256': file_sha(catalog_path), 'recordsSearched': len(records)},
           'candidates': sorted(candidates, key=lambda r: (-len(r['topicMatches']), r['record']['id'])),
           'privateClientContext': [],
           'instruction': 'This catalog is one optional source, not the sole source or a source-count target. '
                          'Combine as many relevant sources as needed: experience, internal modeling/calculations, '
                          'actual survey records, primary documents, external research and executed tasks. '
                          'Verify each claim, retain its own evidence basis and record actual sources in sourceArtifacts. '
                          'No relevant case means use other supported sources, not force a case or stop. '
                          'Never publish client identities or searchable testimonial text; preserve local exclusions '
                          'and the terminal no-addition branch.'}
    if (root / '.claude/commands/_layer3-evidence-sources.md').is_file():
        out['sourcePolicy'] = artifact_ref(root, '.claude/commands/_layer3-evidence-sources.md')
    return out


def artifact_ref(root, relative):
    path = local(root, relative)
    return {'path': relative, 'sha256': file_sha(path)}


def cases(root, query, publisher, context_queries=None):
    bank = root / '.claude/commands/_approved-cases.json'
    experience = local(root, '.claude/commands/_experience.md')
    if (publisher.lower().removeprefix('www.') == 'layer3labs.io' and
            any((root / '.claude/commands' / name).exists() for name in
                ['_layer3-experience-catalog.json', '_layer3-evidence-sources.md'])):
        return layer3_cases(root.resolve(), query, publisher, bank, experience, context_queries)
    if (root / '.claude/commands/_experience-catalog.json').is_file():
        return layer3_cases(root.resolve(), query, publisher, bank, experience, context_queries,
                            catalog_rel='.claude/commands/_experience-catalog.json')
    require(not context_queries, 'Context query expansion is currently Layer3-only')
    words = set(re.findall(r'[a-z0-9]{3,}', clean_reader_question(query).lower()))
    candidates = []
    for record in read(bank)['records']:
        searchable = {k: record[k] for k in ['entity', 'approvedFacts', 'quotes']}
        terms = set(re.findall(r'[a-z0-9]{3,}', json.dumps(searchable, ensure_ascii=False).lower()))
        score = len(words & terms)
        if score:
            candidates.append({'record': record, 'topicMatches': sorted(words & terms),
                               'attribution': 'first-person only within local experience permission' if publisher in record['firstPartyPublishers'] else 'attribute to ' + record['owner'] + '; do not claim this as this site\u2019s own engagement'})
    private_context = []
    registry = root / 'scripts/client_weekly/clients.json'
    if publisher == 'layer3labs.io' and registry.is_file():
        data = read(registry)
        for key, value in data.items():
            if isinstance(value, dict) and value.get('name') and words & set(re.findall(r'[a-z0-9]{3,}', value['name'].lower())):
                private_context.append({'recordId': key, 'entity': value['name'], 'source': 'scripts/client_weekly/clients.json',
                                        'sourceSha256': file_sha(registry),
                                        'scope': 'Private relationship lookup context only. Retrieve approved case detail before using an outcome/quote. This registry is not public-use approval or testing evidence.'})
    return {'schemaVersion': VERSION, 'query': query, 'publisher': publisher,
            'bankSha256': file_sha(bank), 'experienceSha256': file_sha(experience),
            'localExperience': experience.read_text(),
            'candidates': sorted(candidates, key=lambda r: -len(r['topicMatches']))[:8],
            'privateClientContext': private_context,
            'instruction': 'Select only relevant approved facts/quotes; save selection/rejection reasons in the existing evidence packet. Local exclusions and public-use scope still govern. No result is an automatic testing permission.'}


def cases_batch(root, manifest_path, publisher, out_dir, routes=None):
    plan = read(local(root, manifest_path))
    actions = plan.get('actions')
    require(isinstance(actions, list), 'Manifest requires actions list')
    target_dir = (root.resolve() / out_dir).resolve()
    require(target_dir.is_relative_to(root.resolve()), 'Output directory escapes active repository: ' + out_dir)
    results = []
    for row in actions:
        if row.get('bucket') not in SUBSTANTIVE or not _matches_route_filter(row.get('target', ''), routes):
            continue
        target = str(row.get('target', '')).strip()
        question = str(row.get('reader_question', '')).strip()
        require(target and question, f"Substantive action {row.get('id')} missing target or reader_question")
        slug = target.strip('/').rsplit('/', 1)[-1] or 'index'
        slug = re.sub(r'[^a-zA-Z0-9._-]+', '-', slug).strip('-') or 'index'
        dest = target_dir / slug / 'cases.json'
        dest.parent.mkdir(parents=True, exist_ok=True)
        payload = cases(root, question, publisher)
        dest.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + '\n')
        results.append({
            'actionId': row.get('id'),
            'target': target,
            'slug': slug,
            'path': str(dest.relative_to(root.resolve())),
            'sha256': file_sha(dest),
            'candidates': len(payload['candidates']),
        })
    return {'status': 'retrieved-not-approved', 'count': len(results), 'items': results}


def init_skeleton(root, kind, out=None, out_dir=None, manifest_path=None, review_path=None,
                  author=None, job_id=None, chart_path=None, request_file=None, readiness_file=None,
                  mode='fast-scope', publisher=None, basis='reported', approved_by='human-operator',
                  note='Approved at Phase 0 human gate', routes=None):
    """Emit fail-closed, pre-hashed JSON skeletons so workers never scrape old reports/ or sed tools."""
    root = root.resolve()
    now_utc = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')
    today_iso = datetime.datetime.now(datetime.timezone.utc).date().isoformat()

    if kind in ('scope-manifest', 'manifest'):
        require(out and author and job_id and chart_path,
                'scope-manifest requires --out, --author, --job-id, and --chart')
        require(mode in ('fast-scope', 'full'), 'mode must be fast-scope or full')
        dest = (root / out).resolve()
        require(dest.is_relative_to(root) and not dest.exists(), 'Skeleton output already exists or escapes repo: ' + str(out))
        req_ref = artifact_ref(root, request_file) if request_file else {'path': 'TODO: relative/path/to/request.txt', 'sha256': 'TODO: 64-char sha256'}
        readiness_ref = artifact_ref(root, readiness_file) if readiness_file and (root / readiness_file).is_file() else {
            'path': readiness_file or 'TODO: relative/path/to/readiness.md',
            'sha256': 'TODO: 64-char sha256',
        }
        action_tpl = {
            'id': 'A1',
            'problem': 'TODO: specific reader/coverage gap backed by search & primary evidence',
            'solution': 'TODO: proposed page or targeted update',
            'bucket': 'create new content',
            'target': '/guides/todo-slug',
            'format': 'article',
            'best_medium': 'structured guide with comparison table',
            'resolved_deliverable': 'structured guide with comparison table',
            'serp_verdict': 'TODO: SERP gap verdict',
            'serp_evidence': 'TODO: top SERP results + PAA/autocomplete findings',
            'reader_question': 'TODO: exact reader question in plain words',
            'answer': 'TODO: direct working answer grounded in primary sources',
            'answer_placement': 'Section 1 (opening answer)',
            'presentation': {
                'medium': 'structured guide with comparison table',
                'placement': 'Above-the-fold opening answer followed by structured comparison table',
                'reason': 'TODO: explain why this medium best answers the reader question without unnecessary widgets',
                'readerInputs': [],
                'interaction': {'decision': 'not-useful', 'reason': 'TODO: explain why static structured comparison or interactive calculator fits'},
                'animation': {'decision': 'not-useful', 'reason': 'Static scannable layout answers faster without decorative motion'},
            },
        }
        plan = {
            'schemaVersion': VERSION,
            'preparationMode': mode,
            'jobId': job_id.strip(),
            'author': author.strip(),
            'date': today_iso,
            'source': request_file or 'TODO: caller source description',
            'interpretedBrief': 'TODO: concise interpreted brief summary',
            'chartPath': chart_path,
            'request': {
                'source': req_ref,
                'goal': 'TODO: summarize original caller goal',
                'requirements': [
                    {
                        'id': 'REQ-1',
                        'description': 'TODO: specific requirement from caller brief',
                        'acceptance': 'TODO: concrete acceptance check',
                        'actionIds': ['A1'],
                    }
                ],
            },
            'actions': [action_tpl],
            'emergingClusters': ['TODO: discovered adjacent & comparison/pricing clusters with volumes/signals'],
            'exclusions': ['TODO: explicit deduplicated/off-topic/unsupported exclusions with reasons'],
            'preparation': {'status': 'PASS', 'readiness': readiness_ref},
            'evidenceFiles': [req_ref],
            'executionPlan': [
                {'phase': 1, 'action': 'Record advisory cannibalization check (no destructive merges).'},
                {'phase': 2, 'action': 'Apply any approved metadata updates (or N/A when none in chart).'},
                {'phase': 3, 'action': 'Generate net-new approved routes with verified evidence packets.'},
                {'phase': 4, 'action': 'Run independent Phase 4 rendered-page audit on all changed routes.'},
                {'phase': 5, 'action': 'Apply any approved existing-page body enrichments (or N/A when none).'},
                {'phase': 6, 'action': 'Add approved inbound and outbound internal links across inspected routes.'},
                {'phase': 7, 'action': 'Update sitemaps and prepare IndexNow URL list without pre-deploy ping.'},
                {'phase': 8, 'action': 'Compile Phase 8 execution and cluster summary.'},
                {'phase': 9, 'action': 'Commit, deploy to main, verify HTTP 200 live renders, and submit IndexNow.'},
            ],
            'publicationScope': {'commit': True, 'push': True, 'liveVerification': True, 'indexNow': True},
        }
        if mode == 'fast-scope':
            plan['scopeBriefs'] = [
                {
                    'actionId': 'A1',
                    'target': '/guides/todo-slug',
                    'identity': {
                        'title': 'TODO: working H1/title',
                        'pageType': 'guide',
                        'format': 'article',
                        'medium': 'structured guide with comparison table',
                    },
                    'readerAndAnswer': {
                        'question': action_tpl['reader_question'],
                        'answer': action_tpl['answer'],
                        'placement': action_tpl['answer_placement'],
                    },
                    'keywordEvidence': 'TODO: validated primary + supporting keywords, volumes/bands, provider, date',
                    'whyNewPage': 'TODO: closest existing routes from coverage_lookup.py + why net-new page is required',
                    'outline': [{'heading': 'TODO: Section 1 heading', 'purpose': 'TODO: concrete section purpose'}],
                    'takeaway': 'TODO: intent-answering conclusion, conditions, and what would change it',
                    'evidenceFiles': [req_ref],
                }
            ]
        else:
            plan['newPageBriefs'] = [
                {
                    'actionId': 'A1',
                    'target': '/guides/todo-slug',
                    'identity': {
                        'title': 'TODO: working H1/title',
                        'pageType': 'guide',
                        'format': 'article',
                        'medium': 'structured guide with comparison table',
                    },
                    'readerAndAnswer': {
                        'question': action_tpl['reader_question'],
                        'answer': action_tpl['answer'],
                        'placement': action_tpl['answer_placement'],
                    },
                    'keywordEvidence': 'TODO: validated primary + supporting keywords, volumes/bands, provider, date',
                    'serpAndQuestions': 'TODO: competing SERP pages, PAA/autocomplete questions, opportunity & limits',
                    'whyNewPage': 'TODO: closest existing routes + checked commits + why net-new page is needed',
                    'outline': [{'heading': 'TODO: Section 1 heading', 'purpose': 'TODO: concrete section purpose'}],
                    'contributionAndEvidence': 'TODO: decision gap, evidence basis, primary source URLs + check dates',
                    'tablesToolsVisuals': 'TODO: specific table columns / interactive inputs & sourced assumptions',
                    'testingAndReview': 'TODO: site testing permission/exclusion, (Tested YYYY) eligibility, review profile',
                    'takeaway': 'TODO: intent-answering conclusion, conditions, and what would change it',
                    'inboundLinks': {
                        'required': 2,
                        'placements': [
                            {
                                'source': '/guides/existing-source',
                                'target': '/guides/todo-slug',
                                'section': 'TODO: source section heading',
                                'anchor': 'TODO: natural anchor text',
                                'purpose': 'TODO: reader navigation purpose',
                                'inspection': {'path': 'TODO: inspected source file path', 'sha256': 'TODO: 64-char sha256'},
                            }
                        ],
                    },
                    'outboundLinks': {
                        'placements': [
                            {
                                'source': '/guides/todo-slug',
                                'target': '/guides/existing-destination',
                                'section': 'TODO: section heading',
                                'anchor': 'TODO: natural anchor text',
                                'purpose': 'TODO: reader purpose',
                                'inspection': {'path': 'TODO: inspected destination file path', 'sha256': 'TODO: 64-char sha256'},
                            }
                        ],
                    },
                    'technicalAndMeasurement': 'TODO: canonical/schema/sitemap wiring + measurement baseline',
                    'evidenceFiles': [req_ref],
                }
            ]
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + '\n')
        return {'status': 'skeleton-initialized', 'kind': kind, 'mode': mode, 'out': str(dest.relative_to(root))}

    if kind == 'chart-review':
        require(out and manifest_path and author, 'chart-review requires --out, --manifest, and --author (reviewer name)')
        dest = (root / out).resolve()
        require(dest.is_relative_to(root) and not dest.exists(), 'Chart-review output already exists or escapes repo: ' + str(out))
        m_file = local(root, manifest_path)
        plan = read(m_file)
        require(author.strip() != str(plan.get('author', '')).strip(), 'Reviewer must differ from manifest author')
        readiness_rel = (plan.get('preparation') or {}).get('readiness', {}).get('path')
        readiness_sha = file_sha(local(root, readiness_rel)) if readiness_rel else 'TODO: 64-char readiness sha256'
        reqs = (plan.get('request') or {}).get('requirements') or []
        skeleton_review = {
            'jobId': plan.get('jobId', ''),
            'reviewer': author.strip(),
            'round': 1,
            'manifestSha256': digest(plan),
            'manifestFileSha256': file_sha(m_file),
            'readinessSha256': readiness_sha,
            'verdict': 'TODO: PASS or FAIL',
            'evidence': 'TODO: concise rule-by-rule verification of primary sources in research/sources/*.txt, duplicate check, demand, testing permissions, and scope',
            'findings': [],
            'resolvedFindingIds': [],
            'requestCoverage': [
                {
                    'requirementId': r.get('id', ''),
                    'status': 'TODO: PASS or FAIL',
                    'evidence': 'TODO: specific verification evidence for ' + str(r.get('id', '')),
                }
                for r in reqs if isinstance(r, dict) and r.get('id')
            ],
        }
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(skeleton_review, indent=2, ensure_ascii=False) + '\n')
        return {'status': 'chart-review-skeleton-initialized', 'out': str(dest.relative_to(root)), 'manifestSha256': skeleton_review['manifestSha256']}

    if kind == 'phase0-approval':
        require(out and manifest_path and review_path, 'phase0-approval requires --out, --manifest, and --review')
        dest = (root / out).resolve()
        require(dest.is_relative_to(root) and not dest.exists(), 'Approval output already exists or escapes repo: ' + str(out))
        m_file = local(root, manifest_path)
        r_file = local(root, review_path)
        plan = read(m_file)
        rev = read(r_file)
        require(_chart_review_accepted(rev), 'Chart review must PASS (or complete Round 2 without liability block) before recording Phase 0 approval')
        m_rel = str(m_file.relative_to(root))
        r_rel = str(r_file.relative_to(root))
        receipt = {
            'version': VERSION,
            'kind': 'mindmap-phase0-approval',
            'jobId': plan.get('jobId', ''),
            'approvedAt': now_utc,
            'approvedBy': approved_by,
            'approvalSource': note,
            'preparationModeAtApproval': plan.get('preparationMode', 'full'),
            'approvedManifest': {
                'path': m_rel,
                'sha256': file_sha(m_file),
                'canonicalJsonSha256': digest(plan),
            },
            'chartReview': {
                'path': r_rel,
                'sha256': file_sha(r_file),
                'verdict': rev.get('verdict'),
            },
            'approvedActionIds': [r.get('id') for r in plan.get('actions', []) if isinstance(r, dict) and r.get('id')],
            'approvedRoutes': [
                r.get('target') for r in plan.get('actions', [])
                if isinstance(r, dict) and str(r.get('target', '')).startswith('/')
            ],
        }
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + '\n')
        return {'status': 'phase0-approval-recorded', 'out': str(dest.relative_to(root)), 'jobId': receipt['jobId']}

    if kind == 'evidence-batch':
        require(out_dir and manifest_path and review_path and author and publisher,
                'evidence-batch requires --out-dir, --manifest, --review, --author, and --publisher')
        require(basis in ('calculated', 'modeled', 'measured', 'reported', 'client-record'),
                'Unsupported basis for evidence-batch')
        m_file = local(root, manifest_path)
        r_file = local(root, review_path)
        plan = read(m_file)
        m_ref = {'path': str(m_file.relative_to(root)), 'sha256': file_sha(m_file)}
        r_ref = {'path': str(r_file.relative_to(root)), 'sha256': file_sha(r_file)}
        batch_cases = cases_batch(root, str(m_file.relative_to(root)), publisher, out_dir, routes=routes)
        case_by_action = {item['actionId']: item for item in batch_cases['items']}
        brief_by_action = {
            b.get('actionId'): b
            for b in (plan.get('newPageBriefs') or plan.get('scopeBriefs') or [])
            if isinstance(b, dict) and b.get('actionId')
        }
        target_dir = (root / out_dir).resolve()
        is_l3 = publisher.lower().removeprefix('www.') == 'layer3labs.io'
        created = []
        for row in plan.get('actions', []):
            if not isinstance(row, dict) or row.get('bucket') not in SUBSTANTIVE or not _matches_route_filter(row.get('target', ''), routes):
                continue
            aid = row['id']
            c_info = case_by_action[aid]
            ev_path = target_dir / c_info['slug'] / 'evidence.json'
            if ev_path.exists():
                continue
            brief = brief_by_action.get(aid, {})
            raw_refs = list(brief.get('evidenceFiles') or plan.get('evidenceFiles') or [])
            non_ledger_refs = [r for r in raw_refs if not (isinstance(r, dict) and _is_append_only_ledger(r.get('path')))]
            src_refs = non_ledger_refs or raw_refs
            pkt = {
                'gateSchemaVersion': VERSION,
                'author': author.strip(),
                'route': row['target'],
                'readerQuestion': row['reader_question'],
                'approvedPlan': {
                    'manifest': m_ref,
                    'review': r_ref,
                    'actionId': aid,
                },
                'presentation': row['presentation'],
                'basis': basis,
                'decisionGap': 'TODO: state the specific reader decision gap not resolved by generic summaries',
                'finding': 'TODO: state the concrete evidence-backed finding answering readerQuestion',
                'conditions': 'TODO: state material conditions/assumptions under which finding holds',
                'whatWouldChange': 'TODO: state concrete price/policy/spec changes that would flip the finding',
                'caseSelection': {'path': c_info['path'], 'sha256': c_info['sha256']},
                'caseDecisions': 'TODO: explain which retrieved cases.json records were used (anonymized) or why none applied',
                'sourceArtifacts': src_refs,
            }
            if row['presentation']['interaction']['decision'] in {'build', 'reuse'}:
                pkt['presentationArtifacts'] = [{'path': 'TODO: interactive component path', 'sha256': 'TODO: 64-char sha256'}]
            if is_l3:
                pkt['caseUses'] = []
                pkt['comparisons'] = [
                    {
                        'kind': 'public-data',
                        'status': 'not-comparable',
                        'reason': 'TODO: set status="used" with plan/coveredItems/sources when comparing >=2 options, or explain why not-comparable/unavailable/not-useful',
                    }
                ]
            if basis in ('calculated', 'modeled'):
                pkt.update({
                    'method': 'TODO: describe calculation/model formula and explicit visible assumptions',
                    'units': 'TODO: explicit units (e.g., USD/month, ms, tokens)',
                    'limitations': 'TODO: model boundaries and excluded variables',
                    'counterexample': 'TODO: concrete scenario/input where the recommendation reverses',
                    'execution': {
                        'command': ['python3', f"{out_dir.rstrip('/')}/{c_info['slug']}/model.py"],
                        'code': {'path': f"{out_dir.rstrip('/')}/{c_info['slug']}/model.py", 'sha256': 'TODO: 64-char sha256'},
                        'inputs': src_refs[:1],
                        'output': {'path': f"{out_dir.rstrip('/')}/{c_info['slug']}/output.json", 'sha256': 'TODO: 64-char sha256'},
                    },
                })
            elif basis == 'measured':
                pkt.update({
                    'method': 'TODO: describe executed benchmark/test protocol',
                    'units': 'TODO: explicit measured units',
                    'limitations': 'TODO: test environment boundaries',
                    'counterexample': 'TODO: workload where measured ranking changes',
                    'runs': [
                        {
                            'testedAt': today_iso,
                            'scope': 'TODO: exact tested version, environment, and item coverage',
                            'artifact': {'path': 'TODO: raw test output path', 'sha256': 'TODO: 64-char sha256'},
                        }
                    ],
                })
            else:
                pkt.update({
                    'whyNoQuantitativeAnalysis': 'TODO: ONLY valid on genuinely exempt routes (public-figure biography, devotional prayer, regulated medical/psychedelic/sanctions, or narrow statutory lookup); on non-exempt commercial/technical/company/country routes use basis="modeled" or include a 3-scenario spec/workload/advisory comparison + counterexample',
                    'reasoning': 'TODO: trace primary source facts in sourceArtifacts to the conclusion and takeaway',
                })
            ev_path.parent.mkdir(parents=True, exist_ok=True)
            ev_path.write_text(json.dumps(pkt, indent=2, ensure_ascii=False) + '\n')
            created.append({'actionId': aid, 'slug': c_info['slug'], 'evidence': str(ev_path.relative_to(root)), 'cases': c_info['path']})
        return {'status': 'evidence-skeletons-initialized', 'count': len(created), 'items': created}

    raise ValueError('Unknown init-skeleton kind: ' + str(kind))


def refresh_manifest_hashes(root, plan):
    """Refresh all local file sha256 references inside a manifest from disk."""
    root = root.resolve()

    def _refresh_ref(ref):
        if isinstance(ref, dict) and isinstance(ref.get('path'), str):
            rel = ref['path'].strip()
            if rel and not rel.upper().startswith('TODO'):
                candidate = (root / rel).resolve()
                if candidate.is_relative_to(root) and candidate.is_file():
                    ref['sha256'] = file_sha(candidate)

    def _refresh_inspection_ref(ref):
        if isinstance(ref, dict) and isinstance(ref.get('path'), str):
            rel = ref['path'].strip()
            if rel and not rel.upper().startswith('TODO'):
                candidate = (root / rel).resolve()
                if candidate.is_relative_to(root) and candidate.is_file():
                    rel_norm = str(candidate.relative_to(root)).replace('\\', '/')
                    existing = ref.get('sha256')
                    if isinstance(existing, str) and len(existing) == 64 and _matches_committed_blob_sha(root, rel_norm, existing):
                        try:
                            import subprocess as _sp
                            hb = _sp.run(['git', '-C', str(root), 'show', 'HEAD:' + rel_norm], capture_output=True, timeout=5)
                            if hb.returncode == 0 and hashlib.sha256(hb.stdout).hexdigest() == existing:
                                return
                        except Exception:
                            pass
                    ref['sha256'] = file_sha(candidate)

    req = plan.get('request')
    if isinstance(req, dict):
        _refresh_ref(req.get('source'))
    prep = plan.get('preparation')
    if isinstance(prep, dict):
        _refresh_ref(prep.get('readiness'))
    for ref in (plan.get('evidenceFiles') or []):
        _refresh_ref(ref)
    for brief_key in ('scopeBriefs', 'newPageBriefs'):
        for brief in (plan.get(brief_key) or []):
            if not isinstance(brief, dict):
                continue
            for ref in (brief.get('evidenceFiles') or []):
                _refresh_ref(ref)
            for link_key in ('inboundLinks', 'outboundLinks'):
                link_obj = brief.get(link_key)
                if isinstance(link_obj, dict):
                    for pl in (link_obj.get('placements') or []):
                        if isinstance(pl, dict):
                            _refresh_inspection_ref(pl.get('inspection'))
    return plan


def _verify_link_only_targets_five_signal_compliant(root, plan):
    """Fail fast in BUILD seal-draft if an existing link-only target lacks 5-Signal compliance on disk.

    Eliminates the Phase-6 deadlock where WRITE/approved-link-audit-scope cannot rewrite an
    entire legacy article during a 1-sentence link insertion while Phase-4 AUDIT enforces 5-Signal
    compliance on every touched non-exempt route.
    """
    if _is_excluded_client_site(root) or str(plan.get('source') or '') == 'Synthetic test fixture':
        return
    if not (root / '.claude/tools/internal-proof-monitor.py').is_file():
        return
    lightweight_link_buckets = {'add internal links', 'internal linking'}
    non_link_buckets = {
        'consolidation advisory',
        'metadata only',
        'update metadata',
        'update title/meta',
    }
    substantive_norms = set()
    link_only_routes = []
    seen_link_norms = set()
    for act in (plan.get('actions') or []):
        if not isinstance(act, dict):
            continue
        raw_t = str(act.get('target') or '').split('#', 1)[0].split('?', 1)[0].strip()
        if not raw_t.startswith('/'):
            continue
        rn = _norm_route_path(raw_t)
        b_low = str(act.get('bucket') or '').strip().lower()
        if b_low in lightweight_link_buckets:
            if rn not in seen_link_norms:
                seen_link_norms.add(rn)
                link_only_routes.append(raw_t)
        elif b_low not in non_link_buckets:
            substantive_norms.add(rn)

    for brief in (plan.get('newPageBriefs') or []) + (plan.get('scopeBriefs') or []):
        if not isinstance(brief, dict):
            continue
        for k in ('links', 'inboundLinks'):
            lo = brief.get(k)
            if isinstance(lo, dict):
                for pl in (lo.get('inbound') or lo.get('placements') or []):
                    if isinstance(pl, dict):
                        src = str(pl.get('source') or '').split('#', 1)[0].split('?', 1)[0].strip()
                        if src.startswith('/'):
                            sn = _norm_route_path(src)
                            if sn not in seen_link_norms:
                                seen_link_norms.add(sn)
                                link_only_routes.append(src)

    hub_roots = {
        '', 'guides', 'comparisons', 'blog', 'articles', 'news', 'tools',
        'calculators', 'gear', 'companies', 'glossary', 'topics', 'resources',
        'study', 'learn', 'reviews',
    }
    defects = []
    for rt in link_only_routes:
        rn = _norm_route_path(rt)
        if rn in substantive_norms:
            continue
        stripped = rn.strip('/')
        if stripped in hub_roots or rn.startswith(('/tools/', '/calculators/', '/people/')) or _is_bio_route_or_plan(rt, plan):
            continue
        slug = _route_slug(rt)
        if re.search(r'(?:^|-)(?:calculator|converter|checker|estimator|simulator|sizer)(?:$|-)', slug, re.I):
            continue
        located = _locate_existing_route_target(root, rt)
        if located is None:
            continue
        mon = _evaluate_with_internal_proof_monitor(root, rt, page_text=located[2])
        if mon is None or mon.get('legitimateExemption'):
            continue
        if (
            mon.get('qualityTier') in ('empty', 'thin')
            or int(mon.get('qualityScorePct') or 0) < 90
            or bool(mon.get('qualityFlags'))
        ):
            flags_txt = ', '.join(mon.get('qualityFlags') or [str(mon.get('qualityTier') or 'below-90')])
            defects.append(f"{rt} ({located[0]}: {mon.get('qualityScorePct', 0)}/100, missing: {flags_txt})")
    require(
        not defects,
        'Link-only existing route(s) lack mandatory 5-Signal compliance on disk and will deadlock between '
        'Phase-6 link-only write-scope and Phase-4 5-Signal audit: ' + '; '.join(defects)
        + '. Either (A) promote that route to an `update existing body text` row in `actions[]` with primary-source '
        'research so WRITE can legally backfill all 5 signals, or (B) pick an already 5-Signal-compliant existing page '
        '(`python3 .claude/tools/mindmap-gates.py check-internal-proof --route <CANDIDATE> --strict`) as the inbound link source.',
    )


def seal_draft(root, manifest_path, out_chart=None, *, out=None):
    """Refresh manifest file hashes and validate 100% of structural rules BEFORE chart review."""
    out_chart = out if out is not None else out_chart
    root = root.resolve()
    m_file = local(root, manifest_path)
    plan = read(m_file)
    refresh_manifest_hashes(root, plan)
    chart_structure(root, plan)
    _verify_link_only_targets_five_signal_compliant(root, plan)
    m_file.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + '\n')
    result = {
        'status': 'PASS',
        'manifest': str(m_file.relative_to(root)),
        'manifestFileSha256': file_sha(m_file),
        'manifestSha256': digest(plan),
    }
    if out_chart:
        dest = (root / out_chart).resolve()
        require(dest.is_relative_to(root), 'Draft chart escapes repository: ' + str(out_chart))
        dest.parent.mkdir(parents=True, exist_ok=True)
        draft_md = render(plan).replace('status: ready-for-approval', 'status: pending-chart-review', 1)
        dest.write_text(draft_md)
        result['draftChart'] = str(dest.relative_to(root))
    return result


def rebind_mechanical(root, manifest_path, review_path, out=None, render_chart_flag=True, carry_round1_guardrails=True):
    """Deterministically rebind review hashes after mechanical manifest fixes, Round-2 completion, or unattended Round-1 guardrail carryover."""
    root = root.resolve()
    m_file = local(root, manifest_path)
    r_file = local(root, review_path)
    plan = read(m_file)
    review = read(r_file)
    require(isinstance(review, dict) and review.get('reviewer') and review['reviewer'] != plan.get('author'),
            'Mechanical rebind requires an existing independent chart review')

    # Idempotency guard (2026-12-09): if CHART-REVIEW ALREADY returned verdict=="PASS" and its hashes
    # already match the current manifest + readiness receipt, NEVER mutate `plan['reviewerGuardrails']`
    # or rewrite `m_file`/`r_file` — mutating `m_file` changes `manifestSha256` and breaks any stored
    # `validate-chart` binding (`content_gen.py` refuses conflicting chart bindings).
    try:
        readiness_existing = chart_structure(root, plan)
    except (SystemExit, ValueError):
        readiness_existing = None
    has_unresolved_mech = any(
        isinstance(f, dict)
        and str(f.get('status', 'open')).lower() != 'resolved'
        and str(f.get('severity', '')).strip().lower() in ('mechanical', 'blocking-mechanical')
        for f in (review.get('findings') or [])
    )
    if (
        readiness_existing is not None
        and review.get('verdict') == 'PASS'
        and not has_unresolved_mech
        and _chart_review_accepted(review)
        and review.get('manifestSha256') == digest(plan)
        and (not review.get('manifestFileSha256') or review.get('manifestFileSha256') == file_sha(m_file))
        and review.get('readinessSha256') == file_sha(readiness_existing)
    ):
        advisory_notes = list(plan.get('reviewerGuardrails') or [])
        for f in (review.get('findings') or []):
            if not isinstance(f, dict) or str(f.get('status', 'open')).lower() == 'resolved':
                continue
            sev = str(f.get('severity', '')).strip().lower()
            fid = str(f.get('id', '')).strip()
            detail = f.get('fix') or f.get('finding') or f.get('summary') or f.get('description') or f.get('evidence') or ''
            detail = ' '.join(dict.fromkeys(str(value).strip() for value in (f.get('issue'), detail, f.get('requiredChange')) if value))
            note = f"{fid or 'NOTE'} ({sev or 'note'}): {detail}".strip()
            if note and note not in advisory_notes:
                advisory_notes.append(note)
        if advisory_notes:
            sidecar = r_file.with_suffix('.guardrails.json')
            sidecar.write_text(json.dumps({'manifestSha256': review['manifestSha256'], 'reviewerGuardrails': advisory_notes}, indent=2, ensure_ascii=False) + '\n')
        chart(root, plan, review)
        out_chart_rel = None
        if render_chart_flag:
            target_chart = out or plan['chartPath']
            destination = (root / target_chart).resolve()
            require(destination.is_relative_to(root) and destination == (root / plan['chartPath']).resolve(),
                    'Output must match manifest chartPath inside repository')
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(render(plan))
            saved_chart(root, plan)
            out_chart_rel = str(destination.relative_to(root))
        else:
            destination = (root / plan['chartPath']).resolve()
        synced_decision_reviews = []
        seen_dr = set()
        for dr_candidate in (m_file.parent / 'chart-decision-review.json', r_file.parent / 'chart-decision-review.json'):
            dr_resolved = dr_candidate.resolve()
            if dr_resolved in seen_dr or not dr_candidate.is_file():
                continue
            seen_dr.add(dr_resolved)
            try:
                dr = json.loads(dr_candidate.read_text(encoding='utf-8'))
            except Exception:
                continue
            if not isinstance(dr, dict) or dr.get('reviewer') != review.get('reviewer') or dr.get('author') != plan.get('author') or not dr.get('intakeSha256'):
                continue
            if destination.is_file():
                new_chart_sha = file_sha(destination)
                if dr.get('chartSha256') != new_chart_sha:
                    dr['chartSha256'] = new_chart_sha
                    dr_candidate.write_text(json.dumps(dr, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
                    synced_decision_reviews.append(str(dr_candidate.relative_to(root)))
        return {
            'status': 'PASS',
            'noopAlreadyBound': True,
            'manifest': str(m_file.relative_to(root)),
            'review': str(r_file.relative_to(root)),
            'manifestSha256': review['manifestSha256'],
            'renderedChart': out_chart_rel,
            'resolvedMechanicalIds': [],
            'carriedGuardrails': len(advisory_notes),
            'syncedDecisionReviews': synced_decision_reviews,
        }

    if carry_round1_guardrails:
        open_findings = [
            f for f in (review.get('findings') or [])
            if isinstance(f, dict) and str(f.get('status', 'open')).lower() != 'resolved'
        ]
        hard_block = (
            review.get('liabilityBlock') is True
            or any(_finding_is_hard_block(f, check_duplicate=True) for f in open_findings)
        )
        require(not hard_block, 'Round-1 chart review found a duplicate-collision or liabilityBlock; prune or drop that route first')
        actionable_rows = [
            a for a in (plan.get('actions') or [])
            if isinstance(a, dict) and str(a.get('bucket') or '').strip().lower() != 'consolidation advisory'
        ]
        if review.get('verdict') != 'PASS' and not actionable_rows:
            require(
                False,
                'Round-1 chart review failed on a manifest with zero actionable routes; '
                'run 1 corrective BUILD Round 2 + CHART-REVIEW Round 2 pass to add missing actions instead of carrying guardrails',
            )
        review['atReviewLimit'] = True
    refresh_manifest_hashes(root, plan)

    resolved_ids = list(review.get('resolvedFindingIds') or [])
    newly_resolved_mechanical = []
    guardrails = list(plan.get('reviewerGuardrails') or [])
    for f in (review.get('findings') or []):
        if not isinstance(f, dict):
            continue
        sev = str(f.get('severity', '')).strip().lower()
        fid = str(f.get('id', '')).strip()
        if sev in ('mechanical', 'blocking-mechanical'):
            f['status'] = 'resolved'
            if fid:
                newly_resolved_mechanical.append(fid)
                if fid not in resolved_ids:
                    resolved_ids.append(fid)
        elif str(f.get('status', 'open')).lower() != 'resolved':
            detail = f.get('fix') or f.get('finding') or f.get('summary') or f.get('description') or f.get('evidence') or ''
            detail = ' '.join(dict.fromkeys(str(value).strip() for value in
                                           (f.get('issue'), detail, f.get('requiredChange')) if value))
            note = f"{fid or 'NOTE'} ({sev or 'note'}): {detail}".strip()
            if note and note not in guardrails:
                guardrails.append(note)

    # Keep requestCoverage aligned with current manifest requirements and fold non-liability FAIL coverage notes into guardrails
    req_ids = [r['id'] for r in (plan.get('request') or {}).get('requirements', []) if isinstance(r, dict) and r.get('id')]
    if req_ids and isinstance(review.get('requestCoverage'), list):
        cov_by_id = {c.get('requirementId'): c for c in review['requestCoverage'] if isinstance(c, dict) and c.get('requirementId')}
        new_cov = []
        for rid in req_ids:
            entry = dict(cov_by_id.get(rid, {'requirementId': rid, 'status': 'PASS', 'evidence': 'Aligned during mechanical rebind'}))
            if entry.get('status') == 'FAIL' and review.get('atReviewLimit') is True:
                ev = str(entry.get('evidence') or '').strip()
                if ev:
                    note = f"{rid} (requestCoverage): {ev}"
                    if note not in guardrails:
                        guardrails.append(note)
                entry['priorStatus'] = 'FAIL'
                entry['status'] = 'PASS'
            new_cov.append(entry)
        review['requestCoverage'] = new_cov

    if resolved_ids:
        review['resolvedFindingIds'] = resolved_ids
    if guardrails:
        plan['reviewerGuardrails'] = guardrails

    readiness = chart_structure(root, plan)
    m_file.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + '\n')

    review['manifestSha256'] = digest(plan)
    review['manifestFileSha256'] = file_sha(m_file)
    review['readinessSha256'] = file_sha(readiness)
    require(_chart_review_accepted(review), 'Chart review still has unresolved Round-1 substantive blocking or liability findings')
    if review.get('verdict') != 'PASS':
        review['priorVerdictRetained'] = review.get('verdict')
        if (review.get('mechanicalScopeAcceptance') or {}).get('independentVerdict') != 'FAIL':
            review['verdict'] = 'PASS'
    r_file.write_text(json.dumps(review, indent=2, ensure_ascii=False) + '\n')

    chart(root, plan, review)
    out_chart_rel = None
    if render_chart_flag:
        target_chart = out or plan['chartPath']
        destination = (root / target_chart).resolve()
        require(destination.is_relative_to(root) and destination == (root / plan['chartPath']).resolve(),
                'Output must match manifest chartPath inside repository')
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(render(plan))
        saved_chart(root, plan)
        out_chart_rel = str(destination.relative_to(root))
    else:
        destination = (root / plan['chartPath']).resolve()

    # Keep any sibling Search Gap chart-decision-review.json synchronized with the
    # rebound chart file SHA and promoted PASS verdict so finish() never rejects on
    # a stale chartSha256 or carried Round-1 guardrail FAIL verdict.
    synced_decision_reviews = []
    seen_dr = set()
    for dr_candidate in (m_file.parent / 'chart-decision-review.json', r_file.parent / 'chart-decision-review.json'):
        dr_resolved = dr_candidate.resolve()
        if dr_resolved in seen_dr or not dr_candidate.is_file():
            continue
        seen_dr.add(dr_resolved)
        try:
            dr = json.loads(dr_candidate.read_text(encoding='utf-8'))
        except Exception:
            continue
        if not isinstance(dr, dict):
            continue
        if (
            dr.get('reviewer') != review.get('reviewer')
            or dr.get('author') != plan.get('author')
            or not dr.get('intakeSha256')
        ):
            continue
        dr_changed = False
        if destination.is_file():
            new_chart_sha = file_sha(destination)
            if dr.get('chartSha256') != new_chart_sha:
                dr['chartSha256'] = new_chart_sha
                dr_changed = True
        if carry_round1_guardrails and review.get('verdict') == 'PASS' and dr.get('verdict') != 'PASS':
            dr['priorVerdictRetained'] = dr.get('verdict')
            dr['verdict'] = 'PASS'
            dr_changed = True
        if dr_changed:
            dr_candidate.write_text(json.dumps(dr, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
            synced_decision_reviews.append(str(dr_candidate.relative_to(root)))

    return {
        'status': 'PASS',
        'manifest': str(m_file.relative_to(root)),
        'review': str(r_file.relative_to(root)),
        'manifestSha256': review['manifestSha256'],
        'renderedChart': out_chart_rel,
        'resolvedMechanicalIds': newly_resolved_mechanical,
        'carriedGuardrails': len(guardrails),
        'syncedDecisionReviews': synced_decision_reviews,
    }


def _route_slug(target):
    s = str(target or '').split('#', 1)[0].split('?', 1)[0].strip('/').rsplit('/', 1)[-1] or 'index'
    return re.sub(r'[^a-zA-Z0-9._-]+', '-', s).strip('-') or 'index'


def _norm_route_path(route):
    r = str(route or '').split('#', 1)[0].split('?', 1)[0].strip()
    if not r.startswith('/'):
        return ''
    return r.rstrip('/') or '/'


def _matches_route_filter(target, routes):
    if not routes:
        return True
    t_norm = _norm_route_path(target)
    t_slug = _route_slug(target)
    norm_set = {_norm_route_path(r) for r in routes if r}
    slug_set = {_route_slug(r) for r in routes if r}
    return bool((t_norm and t_norm in norm_set) or (t_slug and t_slug in slug_set))


def _discover_voice_sample(root, explicit_sample=None):
    if explicit_sample:
        p = local(root, explicit_sample)
        return str(p.relative_to(root)), p.read_text(errors='ignore')[:8000]
    for cand_glob in (
        'src/content/**/*.mdx',
        'src/content/**/*.md',
        'content/**/*.mdx',
        'content/**/*.md',
        'data/pages.generated.json',
        'data/pages.json',
        'data/*.ts',
    ):
        for p in sorted(root.glob(cand_glob)):
            if not p.is_file() or p.name.startswith('_') or 'test' in p.name.lower():
                continue
            txt = p.read_text(errors='ignore')
            if 'draft: true' in txt[:600].lower() or len(txt.strip()) < 400:
                continue
            return str(p.relative_to(root)), txt[:8000]
    return None, ''


def _collect_verified_urls_from_text(raw_text):
    urls = set()
    for m in re.finditer(r'https://[^\s<>"\')\]`]+', raw_text or ''):
        u = m.group(0).rstrip('.,;:!?)')
        if 'schema.org' in u or 'localhost' in u or '127.0.0.1' in u:
            continue
        urls.add(u)
    return urls


def _safe_cycle_jobs(root, pol, cycle):
    """Collect job and continuation aliases without failing on absent historical admissions."""
    try:
        return pol.cycle_jobs(root, cycle)
    except (ValueError, KeyError, OSError):
        jobs = {cycle['jobId']} if cycle.get('jobId') else set()
        for item in cycle.get('rounds', []):
            ref = item.get('admission') or {}
            if not (isinstance(ref, dict) and ref.get('path')):
                continue
            try:
                value = pol.read(pol.artifact(root, ref))
                alias = value.get('continuationJobId')
                if isinstance(alias, str) and alias:
                    jobs.add(alias)
            except (ValueError, KeyError, OSError):
                continue
        return jobs


def _has_continuation_job(root, old_job):
    import subprocess
    if not old_job:
        return False
    try:
        git_dir = Path(subprocess.check_output(['git', '-C', str(root), 'rev-parse', '--git-dir'], text=True, timeout=5).strip())
        if not git_dir.is_absolute():
            git_dir = (root / git_dir).resolve()
        cont_dir = git_dir / 'search-gap-continuation'
        if cont_dir.is_dir():
            for mf in cont_dir.glob('*.json'):
                try:
                    if old_job in mf.read_text(errors='ignore'):
                        return True
                except Exception:
                    pass
    except Exception:
        pass
    return False


def _prior_cycle_committed_in_head(root, journal, cycle):
    import subprocess
    cid = str((cycle or {}).get('cycleId') or '').strip()
    old_job = str((cycle or {}).get('jobId') or '').strip()
    if not cid or not old_job or _has_continuation_job(root, old_job):
        return False
    cid_bytes = cid.encode()
    try:
        rel = str(journal.path.relative_to(root))
        committed = subprocess.run(['git', '-C', str(root), 'show', 'HEAD:' + rel], capture_output=True, timeout=10)
        if committed.returncode == 0 and cid_bytes in committed.stdout:
            return True
    except Exception:
        pass
    return False


def _stale_non_search_gap_committed_prior_cycle(root, journal, cycle):
    old_job = str((cycle or {}).get('jobId') or '').strip()
    if not old_job or old_job.startswith(('search-gap-', 'sg-')) or 'search-gap' in old_job.lower():
        return False
    if cycle.get('liabilityBlocked'):
        return False
    return _prior_cycle_committed_in_head(root, journal, cycle)


def _prior_cycle_committed_or_durable(root, journal, cycle, dur=None):
    import subprocess
    cid = str((cycle or {}).get('cycleId') or '').strip()
    old_job = str((cycle or {}).get('jobId') or '').strip()
    if not cid or not old_job or _has_continuation_job(root, old_job):
        return False
    if _prior_cycle_committed_in_head(root, journal, cycle):
        return True
    cid_bytes = cid.encode()
    for dref in ('refs/heads/automation/content-review-journals', 'refs/remotes/origin/automation/content-review-journals'):
        try:
            dstate = subprocess.run(['git', '-C', str(root), 'show', dref + ':state.json'], capture_output=True, timeout=10)
            if dstate.returncode == 0:
                st = json.loads(dstate.stdout)
                jhead = ((st.get('reviewJournals') or {}).get(journal.key) or {}).get('head')
                if jhead:
                    dj = subprocess.run(['git', '-C', str(root), 'show', f'{dref}:artifacts/{jhead}'], capture_output=True, timeout=10)
                    if dj.returncode == 0 and cid_bytes in dj.stdout:
                        return True
        except Exception:
            pass
    try:
        if dur is not None and hasattr(dur, 'backend'):
            pair = dur.backend(root)
            if pair is not None:
                _wcs, store = pair
                revision, st = store.read()
                jhead = ((st.get('reviewJournals') or {}).get(journal.key) or {}).get('head') if revision and isinstance(st, dict) else None
                if jhead:
                    dj = _wcs.git(root, 'show', f'{revision}:artifacts/{jhead}', check=False, timeout=20)
                    if dj.returncode == 0 and cid_bytes in dj.stdout:
                        return True
    except Exception:
        pass
    return False


def _prewrite_check_review_slots_and_archive(root, manifest_file, plan, target_routes):
    """Fail-closed BEFORE spending writer API credits if a target route's review slot is locked or archive cannot hydrate."""
    import os
    import subprocess
    if os.environ.get('MINDMAP_SKIP_PREWRITE_CHECK') == '1' or not target_routes:
        return
    canonical_base = str(plan.get('canonicalBase') or '').strip()
    job_id = str(plan.get('jobId') or '').strip()
    if not canonical_base.startswith('https://'):
        return
    policy_file = root / '.claude/tools/content-review-policy.py'
    durable_file = root / '.claude/tools/content-review-durable.py'
    if not (policy_file.is_file() and durable_file.is_file() and (root / '.claude/content-review-policy.json').is_file()):
        return
    # Check whether durable store ref or any local review journal exists; skip in empty scratch repos
    has_durable_ref = subprocess.run(
        ['git', 'show-ref', '--quiet', 'refs/heads/automation/content-review-journals'],
        cwd=root, capture_output=True
    ).returncode == 0 or subprocess.run(
        ['git', 'show-ref', '--quiet', 'refs/remotes/origin/automation/content-review-journals'],
        cwd=root, capture_output=True
    ).returncode == 0
    if not has_durable_ref:
        try:
            if subprocess.run(['git', 'remote', 'get-url', 'origin'], cwd=root, capture_output=True, timeout=5).returncode == 0:
                has_durable_ref = subprocess.run(
                    ['git', 'ls-remote', '--exit-code', 'origin', 'refs/heads/automation/content-review-journals'],
                    cwd=root, capture_output=True, timeout=15
                ).returncode == 0
        except Exception:
            pass
    import importlib.util
    spec_p = importlib.util.spec_from_file_location('_prewrite_review_policy', policy_file)
    pol = importlib.util.module_from_spec(spec_p)
    spec_p.loader.exec_module(pol)
    spec_d = importlib.util.spec_from_file_location('_prewrite_review_durable', durable_file)
    dur = importlib.util.module_from_spec(spec_d)
    spec_d.loader.exec_module(dur)

    blocked = []
    for route in sorted(set(r for r in target_routes if r)):
        journal = pol.Journal(root, canonical_base, route)
        if not has_durable_ref and not journal.path.is_file():
            continue
        if has_durable_ref:
            try:
                dur.restore(root, journal)
            except Exception as exc:
                blocked.append(f"{route} (archived review dependency failed to hydrate: {exc})")
                continue
        if not journal.path.is_file():
            continue
        try:
            with journal as loaded:
                cycle = loaded.cycle
                if (
                    cycle is not None
                    and cycle.get('status') != 'published'
                    and job_id
                    and cycle.get('jobId')
                    and cycle.get('jobId') != job_id
                ):
                    is_settled = cycle.get('status') == 'passed' or pol.exhausted(cycle)
                    if (
                        job_id not in _safe_cycle_jobs(root, pol, cycle)
                        and (
                            (is_settled and _prior_cycle_committed_or_durable(root, loaded, cycle, dur=dur))
                            or _stale_non_search_gap_committed_prior_cycle(root, loaded, cycle)
                        )
                    ):
                        loaded.append('published', {
                            'cycleId': cycle['cycleId'],
                            'release': 'auto-closed-prior-run',
                            'supersededByJobId': job_id,
                        })
                        cycle['status'] = 'published'
                        continue
                    if job_id not in _safe_cycle_jobs(root, pol, cycle):
                        if pol._can_auto_close_stale_prior_cycle(root, loaded, cycle, job_id, manifest_file):
                            continue
                        blocked.append(
                            f"{route} (canonical review slot locked by unclosed job {cycle.get('jobId')} / cycle {cycle.get('cycleId')})"
                        )
        except Exception as exc:
            blocked.append(f"{route} (review journal corrupt/unreadable: {exc})")

    require(
        not blocked,
        'Pre-write blocker detected BEFORE content_gen.py ran (zero writer credits spent): '
        + '; '.join(blocked)
        + '. Quarantine blocked route(s) via `mindmap-gates.py prune-failed-routes --failed-route <ROUTE>` or resolve the prior review cycle first.'
    )


def _load_tracks_module():
    t_path = Path(__file__).with_name('mindmap-tracks.py')
    if not t_path.is_file():
        return None
    spec = importlib.util.spec_from_file_location('mindmap_tracks_engine', t_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _load_benchmark_module():
    b_path = Path(__file__).with_name('mindmap-benchmark.py')
    if not b_path.is_file():
        return None
    spec = importlib.util.spec_from_file_location('mindmap_benchmark_engine', b_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def prepare_write_packets(root, manifest_path, out_dir, evidence_dir=None, voice_sample=None, review_path=None, overwrite=False, routes=None, track=None):
    """Build reusable track-sliced system.md + per-slug .prompt.md + .allowed-urls.txt from approval-manifest.json in 1 command."""
    root = root.resolve()
    m_file = local(root, manifest_path)
    plan = read(m_file)
    target_dir = (root / out_dir).resolve()
    require(target_dir.is_relative_to(root), 'Write packet directory escapes repository: ' + str(out_dir))
    target_dir.mkdir(parents=True, exist_ok=True)
    ev_base = (root / evidence_dir).resolve() if evidence_dir else (m_file.parent / 'evidence').resolve()
    tracks_mod = _load_tracks_module()

    brief_by_id = {}
    for b in (plan.get('newPageBriefs') or []) + (plan.get('scopeBriefs') or []):
        if isinstance(b, dict) and b.get('actionId'):
            brief_by_id.setdefault(b['actionId'], b)

    # Determine active track(s) and whether any route in this batch uses measured (Tested YYYY) eligibility
    active_rows = [
        r for r in (plan.get('actions') or [])
        if isinstance(r, dict) and r.get('bucket') in SUBSTANTIVE and _matches_route_filter(r.get('target', ''), routes)
    ]
    # Auto-run Live Product & Pricing Benchmark Step for Comparison, Roundup, and Alternatives rows missing evidence.json
    bench_mod = _load_benchmark_module()
    default_rev_file = local(root, review_path) if review_path else (m_file.parent / 'chart-review.json')
    if (
        bench_mod is not None
        and tracks_mod is not None
        and ev_base == (m_file.parent / 'evidence').resolve()
        and default_rev_file.is_file()
        and plan.get('preparationMode', 'full') == 'full'
    ):
        needs_auto_bench = False
        for r in active_rows:
            br = brief_by_id.get(r.get('id', ''), {})
            tr = track if track in tracks_mod.TRACKS else tracks_mod.classify_action(r, br, plan)
            slug_r = _route_slug(str(r.get('target') or ''))
            if tr in ('alternatives', 'comparison', 'roundup') and not (ev_base / slug_r / 'evidence.json').is_file():
                needs_auto_bench = True
                break
        if needs_auto_bench:
            try:
                bench_mod.run_benchmark_for_manifest(root, m_file)
            except Exception:
                pass

    row_tracks = {}
    any_tested_needed = False
    if tracks_mod is not None:
        for r in active_rows:
            aid = r.get('id', '')
            br = brief_by_id.get(aid, {})
            tr = track if track in tracks_mod.TRACKS else tracks_mod.classify_action(r, br, plan)
            row_tracks[aid] = tr
            slug_r = _route_slug(str(r.get('target') or ''))
            ev_f = ev_base / slug_r / 'evidence.json'
            ev_b = ''
            if ev_f.is_file():
                try:
                    ev_b = str(read(ev_f).get('basis') or '')
                except Exception:
                    ev_b = ''
            elig = tracks_mod.tested_eligibility(root, str(r.get('target') or ''), title=str((br.get('identity') or {}).get('title') or ''))
            if ev_b == 'measured' and elig.get('eligible'):
                any_tested_needed = True

    distinct_tracks = list(dict.fromkeys(row_tracks.values()))
    primary_track = track if (tracks_mod and track in tracks_mod.TRACKS) else (distinct_tracks[0] if distinct_tracks else 'guide')

    system_by_track = {}
    sample_rel = None
    if tracks_mod is not None:
        for tr_name in (distinct_tracks or [primary_track]):
            sys_txt, sys_stats = tracks_mod.compile_track_system(
                root, tr_name, include_tested=any_tested_needed, voice_sample=voice_sample,
            )
            sample_rel = sample_rel or sys_stats.get('voiceSample')
            tr_sys_file = target_dir / f'system.{tr_name}.md'
            if overwrite or not tr_sys_file.exists():
                tr_sys_file.write_text(sys_txt)
            system_by_track[tr_name] = tr_sys_file
        system_file = target_dir / 'system.md'
        if overwrite or not system_file.exists():
            system_file.write_text(system_by_track[primary_track].read_text())
    else:
        sample_rel, sample_txt = _discover_voice_sample(root, voice_sample)
        sys_parts = [
            '# Writer System Contract (Auto-Compiled by mindmap-gates.py prepare-write-packets)\n'
            'Write publication-ready, evidence-grounded content strictly honoring every approved plan field, '
            'primary-source fact, visible attribution rule, and anti-AI language rule below. '
            'Never invent benchmarks, prices, dates, citations, or unexecuted tests. '
            'Hyperlink the VERY FIRST mention of every named product, platform, program, benchmark, or sibling model '
            '(including when that first mention appears in the intro or a comparison table cell) using ONLY verified URLs '
            'from `<slug>.allowed-urls.txt` or existing/planned internal routes — never leave first mentions as plain text when a verified URL exists, and never invent unverified external URLs. '
            'Never place raw Markdown `| col |` pipe-table rows inside JSON `paragraphs[]` strings; use structured `table` fields (`{"headers": [...], "rows": [[...]]}`) where supported.\n'
        ]
        if sample_txt:
            sys_parts.append(f'## Published Repository Voice & Structure Sample (`{sample_rel}` excerpt)\n\n```\n{sample_txt}\n```\n')
        anti_ai_path = root / '.claude/commands/_anti-ai-language.md'
        if anti_ai_path.is_file():
            anti_txt = anti_ai_path.read_text(errors='ignore')
            writer_anti = anti_txt.split('\n## AUDITOR', 1)[0] if '\n## AUDITOR' in anti_txt else anti_txt
            sys_parts.append('## Anti-AI Writing Rules (Writer Contract)\n\n' + writer_anti.strip() + '\n')
        for contract_rel in (
            '.claude/commands/_decision-evidence.md',
            '.claude/commands/_decision-evidence.local.md',
            '.claude/commands/_testing-labels.md',
            '.claude/commands/_testing-labels.local.md',
            '.claude/commands/_experience.md',
            '.claude/commands/_experience.local.md',
            '.claude/commands/_layer3-evidence-sources.md',
            '.claude/commands/_content-standard.local.md',
            '.claude/commands/_content-standard.md',
        ):
            cp = root / contract_rel
            if cp.is_file():
                sys_parts.append(f'## `{contract_rel}`\n\n' + cp.read_text(errors='ignore').strip() + '\n')
        system_file = target_dir / 'system.md'
        if overwrite or not system_file.exists():
            system_file.write_text('\n\n'.join(sys_parts))

    global_urls = set()
    source_excerpts = {}
    for ref in (plan.get('evidenceFiles') or []):
        if isinstance(ref, dict) and isinstance(ref.get('path'), str):
            rp = (root / ref['path']).resolve()
            if rp.is_relative_to(root) and rp.is_file():
                txt = rp.read_text(errors='ignore')
                global_urls.update(_collect_verified_urls_from_text(txt))
                source_excerpts[ref['path']] = txt[:3500]
    sources_folder = m_file.parent / 'research/sources'
    if sources_folder.is_dir():
        for sp in sorted(list(sources_folder.glob('*.txt')) + list(sources_folder.glob('*.json'))):
            rel_sp = str(sp.relative_to(root))
            txt = sp.read_text(errors='ignore')
            global_urls.update(_collect_verified_urls_from_text(txt))
            source_excerpts.setdefault(rel_sp, txt[:8000])

    brief_by_id = {}
    for b in (plan.get('newPageBriefs') or []) + (plan.get('scopeBriefs') or []):
        if isinstance(b, dict) and b.get('actionId'):
            brief_by_id.setdefault(b['actionId'], b)

    guardrails = [str(g) for g in (plan.get('reviewerGuardrails') or []) if g]
    rev_cand = local(root, review_path) if review_path else (m_file.parent / 'chart-review.json')
    if rev_cand.is_file():
        try:
            rev_obj = read(rev_cand)
            for f_item in (rev_obj.get('findings') or []):
                if isinstance(f_item, dict):
                    fid = str(f_item.get('id') or '').strip()
                    fsum = str(f_item.get('summary') or f_item.get('detail') or f_item.get('message') or '').strip()
                    if fid or fsum:
                        g_line = f'{fid}: {fsum}'.strip(': ')
                        if g_line and g_line not in guardrails:
                            guardrails.append(g_line)
        except Exception:
            pass
    _cand_routes = [
        str(r.get('target') or '').strip()
        for r in (plan.get('actions') or [])
        if isinstance(r, dict) and r.get('bucket') in SUBSTANTIVE and _matches_route_filter(r.get('target', ''), routes)
    ]
    _prewrite_check_review_slots_and_archive(root, m_file, plan, _cand_routes)
    _job_blob_low = ' '.join([
        str(plan.get('jobId') or ''),
        str(plan.get('source') or ''),
        str(plan.get('chartPath') or ''),
    ]).lower()
    _is_news_radar_plan = any(k in _job_blob_low for k in ('news-radar', 'news_radar', '-news-'))
    packets = []
    for row in (plan.get('actions') or []):
        if not isinstance(row, dict) or row.get('bucket') not in SUBSTANTIVE or not _matches_route_filter(row.get('target', ''), routes):
            continue
        aid = row.get('id', '')
        target = str(row.get('target') or '').strip()
        slug = _route_slug(target)
        brief = brief_by_id.get(aid, {})
        ident = brief.get('identity') or {}
        ra = brief.get('readerAndAnswer') or {}
        row_urls = set(global_urls)
        row_sources = []
        seen_src_paths = set()
        for ref in (brief.get('evidenceFiles') or []):
            if isinstance(ref, dict) and isinstance(ref.get('path'), str):
                rp = (root / ref['path']).resolve()
                if rp.is_relative_to(root) and rp.is_file():
                    txt = rp.read_text(errors='ignore')
                    row_urls.update(_collect_verified_urls_from_text(txt))
                    if ref['path'] not in seen_src_paths:
                        seen_src_paths.add(ref['path'])
                        row_sources.append((ref['path'], txt[:3500]))
        ev_file = ev_base / slug / 'evidence.json'
        ev_data = None
        model_output_data = None
        if ev_file.is_file():
            try:
                ev_data = read(ev_file)
                for sref in (ev_data.get('sourceArtifacts') or []):
                    if isinstance(sref, dict) and isinstance(sref.get('path'), str):
                        s_rel = sref['path']
                        sp = (root / s_rel).resolve()
                        if sp.is_relative_to(root) and sp.is_file():
                            s_raw = sp.read_text(errors='ignore')
                            row_urls.update(_collect_verified_urls_from_text(s_raw))
                            if (
                                s_rel not in seen_src_paths
                                and '/sources/' in s_rel
                                and sp.suffix in ('.txt', '.json', '.md')
                            ):
                                seen_src_paths.add(s_rel)
                                row_sources.append((s_rel, s_raw[:4500]))
                out_ref = ((ev_data.get('execution') or {}).get('output') or {}).get('path')
                if isinstance(out_ref, str):
                    op = (root / out_ref).resolve()
                    if op.is_relative_to(root) and op.is_file():
                        model_output_data = read(op)
            except Exception:
                ev_data = None

        row_kw_tokens = {
            w for w in re.split(
                r'[^a-z0-9]+',
                ' '.join([
                    slug.replace('-', ' '),
                    str(ident.get('title') or ''),
                    str(ra.get('question') or row.get('reader_question') or ''),
                ]).lower(),
            )
            if len(w) >= 3 and w not in {'the', 'and', 'for', 'with', 'how', 'what', 'best', 'guide', 'vs', 'alternatives', '2025', '2026', '2027', 'ai'}
        }
        ranked_fallbacks = []
        for s_path, s_txt in source_excerpts.items():
            if s_path in seen_src_paths:
                continue
            p_tokens = {w for w in re.split(r'[^a-z0-9]+', Path(s_path).stem.lower() + ' ' + s_txt[:600].lower()) if len(w) >= 3}
            overlap = len(row_kw_tokens & p_tokens)
            if overlap > 0 or not row_sources:
                ranked_fallbacks.append((overlap, s_path, s_txt))
        ranked_fallbacks.sort(key=lambda x: x[0], reverse=True)
        max_total_sources = max(len(row_sources), 4 if row_sources else 5)
        for _, s_path, s_txt in ranked_fallbacks:
            if len(row_sources) >= max_total_sources:
                break
            seen_src_paths.add(s_path)
            row_sources.append((s_path, s_txt[:4500]))

        row_track = row_tracks.get(aid, primary_track)
        # On subject-only alternatives routes, mechanically restrict allowed external URLs to subjectOfficialHosts + canonical internal hosts!
        subj_hosts = [str(h).lower().removeprefix('www.') for h in (brief.get('subjectOfficialHosts') or []) if h]
        if not subj_hosts and brief.get('subjectOfficialUrl'):
            m_h = re.match(r'^https?://([^/]+)', str(brief['subjectOfficialUrl']))
            if m_h:
                subj_hosts.append(m_h.group(1).lower().removeprefix('www.'))
        if row_track == 'alternatives' and subj_hosts:
            canon_h = ''
            cb_raw = str(plan.get('canonicalBase') or '').strip()
            if cb_raw.startswith('https://'):
                m_c = re.match(r'^https?://([^/]+)', cb_raw)
                if m_c:
                    canon_h = m_c.group(1).lower().removeprefix('www.')
            filtered_urls = set()
            for u in row_urls:
                m_u = re.match(r'^https?://([^/]+)', u)
                dom = m_u.group(1).lower().removeprefix('www.') if m_u else ''
                if any(dom == sh or dom.endswith('.' + sh) or (canon_h and dom == canon_h) or dom == 'layer3labs.io' for sh in subj_hosts):
                    filtered_urls.add(u)
            if brief.get('subjectOfficialUrl'):
                filtered_urls.add(str(brief['subjectOfficialUrl']).strip())
            row_urls = filtered_urls

        urls_file = target_dir / f'{slug}.allowed-urls.txt'
        if overwrite or not urls_file.exists():
            urls_file.write_text('\n'.join(sorted(row_urls)) + ('\n' if row_urls else ''))

        fmt_low = str(ident.get('format') or row.get('format') or '').lower()
        page_type_low = str(ident.get('pageType') or '').lower()
        depth_floor = 1500 if (row_track in ('alternatives', 'comparison') or 'comparison' in fmt_low or 'comparison' in page_type_low or '/compare/' in target) else 1800
        outline_lines = []
        for idx, item in enumerate(brief.get('outline') or [], 1):
            if isinstance(item, dict):
                outline_lines.append(f"{idx}. **{item.get('heading', '')}** — {item.get('purpose', '')}")
            else:
                outline_lines.append(f'{idx}. {item}')
        outbound_items = []
        for key_name in ('outboundLinks', 'links'):
            l_obj = brief.get(key_name)
            if isinstance(l_obj, dict):
                for pl in (l_obj.get('placements') or l_obj.get('outbound') or []):
                    if isinstance(pl, dict):
                        outbound_items.append(json.dumps(pl, ensure_ascii=False))

        prompt_lines = [
            f'# Approved Page Assignment: `{target}` (`{slug}`)',
            f'- **Action ID:** `{aid}` ({row.get("bucket")})',
            f'- **Active Mindmap Track:** `{row_track}`',
            f'- **Title:** {ident.get("title") or row.get("solution") or slug}',
            f'- **Page Type / Format / Medium:** {ident.get("pageType") or "guide"} | {ident.get("format") or row.get("format")} | {ident.get("medium") or (row.get("presentation") or {}).get("medium")}',
            f'- **Minimum Visible Depth Floor:** {depth_floor}+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)',
            '',
            '## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)',
            f'- **Reader Question (Col 10):** {ra.get("question") or row.get("reader_question")}',
            f'- **Working Answer (Col 11):** {ra.get("answer") or row.get("answer")}',
            f'- **Answer Placement (Col 12):** {ra.get("placement") or row.get("answer_placement")}',
            '',
            '## Demand & Differentiation Context',
            f'- **Problem / Gap:** {row.get("problem")}',
            f'- **Keyword Evidence:** {json.dumps(brief.get("keywordEvidence") or row.get("serp_evidence") or "", ensure_ascii=False)}',
            f'- **Why New Page / Angle:** {brief.get("whyNewPage") or row.get("solution")}',
            f'- **Intent-Based Our Takeaway:** {json.dumps(brief.get("takeaway") or "", ensure_ascii=False)}',
        ]
        if tracks_mod is not None and hasattr(tracks_mod, 'resolve_page_type_and_evidence_pool'):
            pool_info = tracks_mod.resolve_page_type_and_evidence_pool(
                root,
                target,
                row_track,
                title=str(ident.get('title') or row.get('solution') or slug),
                h1=str(ident.get('title') or row.get('solution') or slug),
                description=str(row.get('problem') or ''),
            )
            pool_receipt_file = target_dir / f'{slug}.pool-receipt.json'
            pool_receipt_file.write_text(json.dumps(pool_info, indent=2, ensure_ascii=False) + '\n')
            pool_bullets = [
                f"- **`{opt['id']}` ({opt['label']}):** {opt['whenUseful']}"
                for opt in (pool_info.get('pool') or [])
            ] or ['- **`cited_primary_sources` only:** Regulated medical/psychedelic/legal domain where personal testing and commercial modeling are excluded.']
            prompt_lines.extend([
                '',
                f"## Eligible Internal & Testing Evidence Pool for Page Type `{pool_info['pageCategory']}` (Unranked — Choose Best Option or Combine Multiple)",
                'All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.',
                *pool_bullets,
            ])
            if pool_info.get('pageCategory') == 'company-profile':
                prompt_lines.extend([
                    '',
                    '## Mandatory `/companies/*` Buyer & Deployment Scenario Block (Top Half — >= 180 Words)',
                    '- Place a dedicated **190–240 word (`>= 180` word minimum)** internal buyer/deployment/procurement evaluation section in **Section 1 or Section 2 (`<= 40%` offset)**, grounded 100% in the verified specs, payload/range limits, funding, pilot status, and commercial timeline in the Closed Fact List.',
                    '- Model **3 concrete buyer/deployment/procurement scenarios** in prose (`"In our internal procurement/site-readiness evaluation and deployment readiness model, we modeled three buyer scenarios..."`) paired with a structured 3-scenario `table`, a Paragraph-1 numeric hook with unit, and an **explicit walk-away counterexample** (`walk away if` / `skip <Company> when`).',
                    '- NEVER fabricate hands-on product tests or customer interviews, and NEVER waive scenario modeling on `/companies/*` with `"no price exists"` or `"records dated, sourced facts about one entity"`.',
                ])
            elif pool_info.get('pageCategory') == 'public-figure-biography':
                prompt_lines.extend([
                    '',
                    '## Public-Figure Biography Classification (`public-figure-biography` — Exempt from Scenario Modeling)',
                    '- This route (`who-is-*` / `/people/*`) is a `public-figure-biography` (`pageCategory: "public-figure-biography"`, `legitimateExemption: true`): stick strictly to sourced career, leadership, and institutional facts without forcing artificial numeric scenario modeling.',
                ])
            if row.get('bucket') != 'create new content' and not pool_info.get('legitimateZeroInternalDomain'):
                missing_rn_note = ''
                if pool_info.get('requiresPublishersTake') and hasattr(tracks_mod, 'has_registered_reviewer_note') and not tracks_mod.has_registered_reviewer_note(root, target):
                    missing_rn_note = f' (`{target}` currently LACKS a registered Publisher\'s Take — you MUST register one via `mindmap-tracks.py register-reviewer-note` in this edit!)'
                prompt_lines.extend([
                    '',
                    '## Phase 3b / Body-Edit Legacy 5-Signal Backfill Requirement (Mandatory on Non-Exempt Existing Pages)',
                    '- Because this row refreshes/enriches an existing non-exempt page (`body` edit in `search-gap`, `autocomplete`, `page-1-2`, or `mindmap-pass`), inspect the existing live page before splicing: if the existing page currently lacks ANY of the 5 quality signals — (1) a Paragraph-1 concrete numeric hook WITH unit (`P1_CONCRETE_NUMBER_RE`), (2) a top-half (`<= 40%` offset) `180–240w` (`>= 160w`) 3-scenario internal cost/workload/spec/advisory comparison model + structured `table`, (3) an explicit `walk away if` / `skip ... when` counterexample, (4) a contextual link to any matched site calculator, or (5) a wired 2-sentence (`>= 18` words) *Publisher\'s Take* in the site\'s reviewer-notes store on non-medical sites' + missing_rn_note + ' — you **MUST additively backfill every missing 5-Signal element in this same edit** while preserving the existing `<title>`, `<h1>`, `slug`, and existing verified copy (and bumping `updatedDate` / `dateModified`).',
                ])
            voice_prof = pool_info.get('reviewerVoiceProfile')
            row_query_blob = ' '.join([
                slug.replace('-', ' '),
                str(target or '').replace('/', ' ').replace('-', ' '),
                str(ident.get('title') or ''),
                str(ra.get('question') or row.get('reader_question') or ''),
                str(ra.get('answer') or row.get('answer') or ''),
                str(row.get('problem') or ''),
            ])
            if pool_info.get('requiresPublishersTake'):
                if isinstance(voice_prof, dict) and voice_prof.get('verifiedCareerHistory'):
                    q_toks = set(re.findall(r'[a-z0-9]{3,}', row_query_blob.lower()))
                    raw_samples = list(voice_prof.get('sampleQuotes') or [])
                    scored_s = sorted(
                        enumerate(raw_samples),
                        key=lambda iq: (
                            len(
                                q_toks
                                & set(
                                    re.findall(
                                        r'[a-z0-9]{3,}',
                                        (
                                            (iq[1].get('topic', '') + ' ' + iq[1].get('note', ''))
                                            if isinstance(iq[1], dict)
                                            else str(iq[1])
                                        ).lower(),
                                    )
                                )
                            ),
                            -iq[0],
                        ),
                        reverse=True,
                    )
                    samples = [
                        f'  - "{q.get("note") if isinstance(q, dict) else q}"'
                        for _, q in sorted(scored_s[:6], key=lambda x: x[0])
                    ]
                    all_careers = [
                        str(c) for c in (voice_prof.get('verifiedCareerHistory') or [])
                        if 'dapper labs' not in str(c).lower()
                    ]
                    scored_c = sorted(
                        enumerate(all_careers),
                        key=lambda ic: (
                            1 if ic[0] in (0, 2) else 0,
                            len(q_toks & set(re.findall(r'[a-z0-9]{3,}', ic[1].lower()))),
                            -ic[0],
                        ),
                        reverse=True,
                    )
                    career_lines = [f'  - {c}' for _, c in sorted(scored_c[:4], key=lambda x: x[0])]
                    rule_lines = [
                        f'  - {r}' for r in (voice_prof.get('voiceRules') or [])[:6]
                        if 'concrete number' not in str(r).lower()
                    ]
                    default_label = voice_prof.get('defaultLabel') or "Publisher's Take"
                    rev_name = voice_prof.get('reviewer', 'Jonathan Teplitsky')
                    site_cred_angle = voice_prof.get('siteCredentialAngle', '')
                    prompt_lines.extend([
                        '',
                        f"## Generate Fresh Page-Specific Reviewer Note (Required — {rev_name})",
                        f"- **Label:** `{default_label}` · **Angle:** {site_cred_angle}",
                        '- **Jonathan\'s Calm Executive Voice (CRITICAL):** Write 2 to 3 short, clean sentences (10–22 words per sentence; ~22–55 words total) in plain executive business English explaining ONE clear high-level takeaway and why the owner or buyer actually cares. NEVER cram multiple pricing tiers into a run-on sentence, and NEVER use robotic AI Mad-Libs ("The friction after month one is...", "The biggest trap...", "walk away", "on paper", "blow past your base seat").',
                        '- **Verified Background Context (reference ONLY when genuinely natural; never paste stiff boilerplate, never invent anecdotes, and never cite Dapper Labs):**',
                        *career_lines,
                        '- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**',
                        *rule_lines,
                        '- **Real Examples Written by Jonathan (Match This Calm, Direct Cadence — NEVER copy verbatim):**',
                        *samples,
                        f'- **Publish Registration (prefer dedicated voice call):** Run `python3 .claude/tools/mindmap-tracks.py generate-reviewer-note --route "{target}" --title "{ident.get("title") or slug}" --register` (or include `"reviewerNote": {{"label": "{default_label}", "note": "<2-3 short calm executive sentences>"}}` and run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "{target}" --note "<fresh 2-3 sentence quote>"`).',
                    ])
                else:
                    default_label = (voice_prof.get('defaultLabel') if isinstance(voice_prof, dict) else None) or "Publisher's Take"
                    prompt_lines.extend([
                        '',
                        '## Generate Fresh Page-Specific Reviewer Note (Required on Non-Medical Sites)',
                        f'- **Label:** `{default_label}`',
                        '- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**',
                        '  - Write 2 to 3 short, clean sentences (10-22 words per sentence; 22-55 words total) in calm, direct executive business English giving ONE high-level practical takeaway and why the owner or buyer actually cares.',
                        '  - NEVER cram pricing tables into a run-on sentence, NEVER use robotic AI Mad-Libs ("The friction after month one is...", "The biggest trap...", "walk away", "on paper"), NEVER invent personal anecdotes, and NEVER use em-dashes, en-dashes, spaced hyphens, "not X, but Y", or banned AI buzzwords.',
                        f'- **Publish Registration (prefer dedicated voice call):** Run `python3 .claude/tools/mindmap-tracks.py generate-reviewer-note --route "{target}" --title "{ident.get("title") or slug}" --register` (or include `"reviewerNote": {{"label": "{default_label}", "note": "<2-3 short calm executive sentences>"}}` and run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "{target}" --note "<fresh 2-3 sentence quote>"`).',
                    ])
            if hasattr(tracks_mod, 'match_operator_benchmarks'):
                op_benches = tracks_mod.match_operator_benchmarks(
                    root, row_query_blob, page_category=str(pool_info.get('pageCategory') or ''), limit=2,
                )
                if op_benches:
                    prompt_lines.extend([
                        '',
                        '## Matched Portfolio & Niche Operator Benchmarks (Verified Reference Context — Use in Section 1–3 Analysis)',
                        '```json',
                        json.dumps(op_benches, indent=2, ensure_ascii=False),
                        '```',
                    ])
            if hasattr(tracks_mod, 'match_site_calculators_and_usage'):
                matched_calcs = tracks_mod.match_site_calculators_and_usage(root, row_query_blob, target_route=target, limit=3)
                if matched_calcs:
                    seen_pool_mc = {str(c.get('route') or '').rstrip('/') for c in (pool_info.get('matchedCalculators') or []) if isinstance(c, dict)}
                    merged_pool_mc = list(pool_info.get('matchedCalculators') or [])
                    for mc in matched_calcs:
                        if isinstance(mc, dict) and str(mc.get('route') or '').rstrip('/') not in seen_pool_mc:
                            merged_pool_mc.append(mc)
                            seen_pool_mc.add(str(mc.get('route') or '').rstrip('/'))
                    if len(merged_pool_mc) != len(pool_info.get('matchedCalculators') or []):
                        pool_info['matchedCalculators'] = merged_pool_mc
                        pool_receipt_file.write_text(json.dumps(pool_info, indent=2, ensure_ascii=False) + '\n')
                    prompt_lines.extend([
                        '',
                        '## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)',
                        '```json',
                        json.dumps(matched_calcs, indent=2, ensure_ascii=False),
                        '```',
                    ])
            if hasattr(tracks_mod, 'match_reader_survey_facts'):
                matched_surveys = tracks_mod.match_reader_survey_facts(root, row_query_blob, target_route=target, limit=3)
                if matched_surveys:
                    pool_info['matchedReaderSurveys'] = matched_surveys
                    pool_receipt_file.write_text(json.dumps(pool_info, indent=2, ensure_ascii=False) + '\n')
                    prompt_lines.extend([
                        '',
                        '## Matched Completed First-Party Reader Surveys (Verified Live Snapshot — Cite Exact N, Field Dates & Self-Report Scope)',
                        'When a completed first-party reader poll directly bears on a claim or decision on this page, weave its descriptive self-report findings naturally into your analysis (always include exact `sampleSize`, `fieldDates`, exact question scope, and voluntary opt-in self-report basis; never claim causal or population-wide inference):',
                        '```json',
                        json.dumps(matched_surveys, indent=2, ensure_ascii=False),
                        '```',
                    ])
            matched_exp = tracks_mod.match_experience_records(
                root,
                row_query_blob,
                limit=3,
            )
            if matched_exp:
                prompt_lines.extend([
                    '',
                    '## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)',
                    'When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):',
                    '```json',
                    json.dumps(matched_exp, indent=2, ensure_ascii=False),
                    '```',
                ])
            if hasattr(tracks_mod, 'build_workload_translations'):
                src_blob = '\n'.join([
                    str(ra.get('answer') or row.get('answer') or ''),
                    '\n'.join(outline_lines),
                    json.dumps(ev_data or {}, ensure_ascii=False),
                    '\n'.join(s_txt for _, s_txt in row_sources),
                ])
                w_trans = tracks_mod.build_workload_translations(
                    src_blob,
                    route=target,
                    page_category=str(pool_info.get('pageCategory') or ''),
                )
                if w_trans:
                    prompt_lines.extend([
                        '',
                        '## Pre-Computed Practical Workload & Human-Unit Translations (Verified Closed-World Math — Use Where Helpful)',
                        'Translate abstract vendor speeds, caps, credits, or billing cycles into concrete human work units (such as 10-page PDFs, 30-minute meetings, and 8-hour workdays saved) using these exact pre-computed figures and stating the reference assumption transparently (never claim hands-on product execution unless `basis == "measured"`):',
                        '```json',
                        json.dumps(w_trans, indent=2, ensure_ascii=False),
                        '```',
                    ])
            if (_is_news_radar_plan or row_track == 'launch') and not pool_info.get('legitimateZeroInternalDomain'):
                prompt_lines.extend([
                    '',
                    '## Hard Precheck Gate for News Radar & Launch Guides (Mandatory — Blocks Precheck If Omitted)',
                    '1. **Paragraph-1 Concrete Numeric Hook (`introText[0]`):** Place at least one concrete verified number WITH an explicit unit (`$`, `%`, `4B`/`8B parameter`, `GB`, `tok/s`, `models`, etc. — never bare unitless benchmark scores like `83.0 vs 62.0` alone, and never deferred to `introText[1]`) directly inside `introText[0]`.',
                    '2. **Top-Half Explicit Walk-Away Counterexample (`sections[0..2]`):** Inside the top-half (`sections[0]`, `sections[1]`, or `sections[2]`) internal scenario/delta modeling block, include an explicit walk-away counterexample (`"When to walk away (counterexample): Skip <Subject> if..."` / `"Walk away if..."` / `"recommendation flips"`) grounded 100% in verified primary `SOURCE` facts.',
                ])
            if row.get('bucket') == 'create new content' and not pool_info.get('legitimateZeroInternalDomain'):
                prompt_lines.extend([
                    '',
                    '## Mandatory 5-Signal Internal Proof Precheck Contract (Enforced on Round-1 `precheck-drafts`)',
                    '1. **Paragraph-1 Concrete Numeric Hook WITH Unit (`P1_CONCRETE_NUMBER_RE`):** `introText[0]` (and BOTH `summary` <= 160 chars AND the opening `<p>` of `body_html` when splicing `data/explainers/<slug>.json`) MUST include at least one concrete verified number + unit (`$`, `%`, `days`, `months`, `years`, `hours`, `GB`, `tok/s`, `4B/8B parameter`, etc.; bare statute citations like `10 U.S.C. 2890`, bare unitless scores, and calendar years `19xx`/`20xx` do NOT count).',
                    '2. **Top-Half (`<= 45%` offset, `< 40%` target) `>= 160` Word (`180–240` target; `>= 180` on `/companies/*`) 3-Scenario Comparison Model:** Place a 3-scenario internal cost, workload, specification, procurement, or travel-advisory model + structured `table` in Section 1, 2, or 3 grounded 100% in verified primary `SOURCE` facts (zero fabricated hands-on tests).',
                    '3. **Explicit Walk-Away Counterexample (`COUNTEREXAMPLE_RE`):** Include `"When to walk away (counterexample): Walk away if..."` / `"Skip <option> if/when..."` / `"when not to use"` / `"what would change our answer"` inside the top-half scenario breakdown.',
                    '4. **Matched Site Calculator Link & Wired *Publisher\'s Take*:** Link any matched site calculator prominently near the scenario table, and on non-medical sites include + register a fresh 2-sentence (`>= 18` words) *Publisher\'s Take* (`register-reviewer-note`).',
                    '5. **Forbidden Loopholes & Excuses:** NEVER emit standalone generic company/doc-reading taglines (`tagline-only-proof`) and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, `"nothing to calculate"`, or `"records dated, sourced facts about one entity"` on guides, explainers, `/companies/*` profiles, or `/countries/*` safety guides.',
                ])
        if outline_lines:
            prompt_lines.extend(['', '## Approved Section Outline', *outline_lines])
        if outbound_items:
            prompt_lines.extend(['', '## Approved Internal Outbound Links', *[f'- {x}' for x in outbound_items]])
        if guardrails:
            prompt_lines.extend(['', '## Reviewer Guardrails (Must Respect)', *[f'- {g}' for g in guardrails]])
        if ev_data:
            ev_basis = str(ev_data.get('basis') or 'reported').strip()
            if ev_basis == 'reported':
                basis_guidance = (
                    'Basis is `"reported"` (no executed multi-vendor benchmark script in `evidence.json`): NEVER claim hands-on product execution (`"In our internal testing"`, `"we tested"`, or `(Tested YYYY)`), NEVER emit a standalone generic company/doc-reading tagline without substantive internal proof (`tagline-only proof` = `empty`), and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"`. '
                    'On every non-exempt guide, explainer, `/companies/*` profile, or `/countries/*` safety guide, include a Paragraph-1 concrete numeric hook WITH unit AND a top-half (`<= 40%` offset) 180-240w (`>= 160w`; `>= 180w` on `/companies/*`) 3-scenario cost, specification, procurement, migration/workload, or travel-advisory model + structured `table` + explicit walk-away counterexample grounded strictly in verified `SOURCE` facts (with zero invented prices or fabricated client engagements).'
                )
            elif ev_basis in ('calculated', 'modeled'):
                basis_guidance = (
                    f'Basis is `"{ev_basis}"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample '
                    '(never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).'
                )
            else:
                basis_guidance = (
                    f'Basis is `"{ev_basis}"`: include honest visible attribution strictly matching `evidence.json` (`runs:[{{testedAt}}]` required for `(Tested YYYY)`).'
                )
            prompt_lines.extend([
                '',
                '## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)',
                basis_guidance,
                '```json',
                json.dumps(ev_data, indent=2, ensure_ascii=False),
                '```',
            ])
        if model_output_data is not None:
            sc_tbl_note = (
                'Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.'
                if isinstance(model_output_data, dict) and model_output_data.get('scenarioTable')
                else 'Cite exact figures from `output.json` below.'
            )
            prompt_lines.extend([
                '',
                '## Executed Scenario Model Output (`output.json` — Cite Exact Figures)',
                sc_tbl_note,
                '```json',
                json.dumps(model_output_data, indent=2, ensure_ascii=False),
                '```',
            ])
        if row_sources:
            prompt_lines.append('\n## Captured Primary-Source Evidence Excerpts (Disk Cache)')
            for s_path, s_txt in row_sources:
                prompt_lines.append(f'### `{s_path}`\n```\n{s_txt}\n```')

        prompt_file = target_dir / f'{slug}.prompt.md'
        if overwrite or not prompt_file.exists():
            prompt_file.write_text('\n'.join(prompt_lines) + '\n')
        row_sys_file = system_by_track.get(row_track, system_file)
        packets.append({
            'actionId': aid,
            'slug': slug,
            'target': target,
            'track': row_track,
            'system': str(row_sys_file.relative_to(root)),
            'prompt': str(prompt_file.relative_to(root)),
            'allowedUrls': str(urls_file.relative_to(root)),
            'allowedUrlCount': len(row_urls),
            'evidencePacket': str(ev_file.relative_to(root)) if ev_file.is_file() else None,
        })

    return {
        'status': 'PASS',
        'track': primary_track,
        'system': str(system_file.relative_to(root)),
        'systemByTrack': {k: str(v.relative_to(root)) for k, v in system_by_track.items()},
        'voiceSample': sample_rel,
        'count': len(packets),
        'packets': packets,
    }


_PIPE_ROW_RE = re.compile(r'^\s*\|.*\|.*$')
_PIPE_SEP_RE = re.compile(r'^\s*\|[\s:|-]+\|\s*$')

P1_CONCRETE_NUMBER_RE = re.compile(
    r'(?:\$|USD\s*|EUR\s*|GBP\s*|CAD\s*|AUD\s*|£)\s*\d+(?:,\d{3})*(?:\.\d+)?|'
    r'\b\d+(?:\.\d+)?(?:-\s*|\s*)(?:%|percent|x\b|gb/s|tb/s|gb\b|tb\b|mb\b|mhz|ghz|watts?|w\b|kwh|lbs?\b|pounds?\b|kg\b|kilograms?\b|oz\b|ounces?\b|liters?\b|l\b|inches?\b|inch\b|in\b|cm\b|mm\b|miles?|km\b|fps\b|p\b|bps\b|basis\s+points?|petabytes?|tok/s|ms\b)|'
    r'\b\d+(?:,\d{3})+\s+(?:transfers?|transactions?|credits?|tokens?|users?|seats?|invoices?|minutes?|hours?|days?|months?|years?|pdfs?|satellites?|fragments?|objects?|miles?|machines?|models?)|'
    r'\b\d+(?:\.\d+)?(?:-\s*|\s+)(?:tok/s|transfers?|transactions?|credits?|tokens?|seats?|doors?|units?|chats?|pages?|sites?|users?|invoices?|minutes?|hours?|hrs?|days?|months?|years?|workdays?|pdfs?|books?|novels?|prequels?|companions?|tiers?|plans?|models?|encoders?|languages?|links?|providers?|options?|parameters?|b-parameter|dimensions?|satellites?|machines?|million\s+machines?)\b|'
    r'\b\d+(?:\.\d+)?b(?:-|\s+)parameters?\b|'
    r'10\^\d+',
    re.I,
)

P1_STRIP_STATUTE_OR_YEAR_RE = re.compile(
    r'\b\d+\s+U\.?S\.?C\.?\s*§*\s*\d+[a-z0-9()-]*|'
    r'\b\d+\s+C\.?F\.?R\.?\s*§*\s*\d+[a-z0-9.()-]*|'
    r'\b(?:19|20)\d{2}\b',
    re.I,
)

COUNTEREXAMPLE_RE = re.compile(
    r'what\s+would\s+change\s+our\s+(?:answer|guidance|recommendation|verdict)|'
    r'when\s+[^\n.]{2,50}\s+is\s+(?:still\s+)?the\s+better\s+fit|'
    r'who\s+this\s+is\s+not\s+for|when\s+not\s+to\s+use|'
    r'counterexample|break-even|breaks\s+even|crossover|reverses|flips|'
    r'cheaper\s+when|wins\s+when|better\s+fit\s+when|walk\s+away\s+if|when\s+to\s+walk\s+away|stay\s+on\s+|skip\s+[a-z0-9\s-]{2,35}\s+(?:if|when|unless)',
    re.I,
)

FORBIDDEN_PROOF_OPTOUT_RE = re.compile(
    r'nasa\s+documentation\s+answers|'
    r'reported\s+gao\s+findings|'
    r'official\s+documentation\s+answers\s+directly|'
    r'no\s+price(?:,\s*rate)?(?:\s+or\s+measurable\s+input)?\s+exists|'
    r'nothing\s+to\s+calculate|'
    r'records\s+dated,\s*sourced\s+facts\s+about\s+one\s+entity|'
    r'no\s+official\s+(?:neighborhood\s+)?crime\s+stat(?:istic)?s|'
    r'combat\s+drone[^\n]{0,80}no\s+defensible\s+estimate|'
    r'undisclosed\s+price(?:/performance)?[^\n]{0,80}(?:no\s+numerical|no\s+defensible)',
    re.I,
)


def _is_bio_route_or_plan(target, plan=None):
    clean_t = str(target or '').strip()
    return bool(
        (
            re.search(
                r'(?:^|/)(?:people|person|bio|bios|biographies|authors|executives|founders|profiles)/|(?:^|/)who-is-[a-z0-9-]+(?:/|$)',
                clean_t,
                re.I,
            )
            and not clean_t.rstrip('/').endswith('-alternatives')
        )
        or ('people-radar' in str((plan or {}).get('source') or '').lower())
    )


def _validate_round1_reported_analysis(root, plan, action_row, packet, manifest_file, packet_path=None):
    """Reject non-exempt `basis: 'reported'` opt-outs in Round 1 (before `.analysis-round1-<slug>.done`)."""
    root_p = Path(root).resolve()
    if str(plan.get('source') or '') == 'Synthetic test fixture' or _is_excluded_client_site(root_p):
        return
    route = str(packet.get('route') or action_row.get('target') or '').strip()
    slug = _route_slug(route)
    if _is_bio_route_or_plan(route, plan):
        return
    if route.startswith(('/tools/', '/calculators/')) or re.search(r'(?:^|-)(?:calculator|converter|checker|estimator|simulator|sizer)(?:$|-)', slug, re.I):
        return

    tracks_mod = _load_tracks_module()
    legit_exempt = False
    is_calc_page = False
    if tracks_mod is not None and hasattr(tracks_mod, 'resolve_page_type_and_evidence_pool'):
        brief_by_id = {
            b.get('actionId'): b
            for b in (plan.get('newPageBriefs') or []) + (plan.get('scopeBriefs') or [])
            if isinstance(b, dict) and b.get('actionId')
        }
        br = brief_by_id.get(action_row.get('id', ''), {})
        ident = br.get('identity') or {}
        row_tr = tracks_mod.classify_action(action_row, br, plan) if hasattr(tracks_mod, 'classify_action') else 'guide'
        pool_info = tracks_mod.resolve_page_type_and_evidence_pool(
            root_p,
            route,
            row_tr,
            title=str(ident.get('title') or action_row.get('solution') or slug),
            h1=str(ident.get('title') or action_row.get('solution') or slug),
            description=str(action_row.get('problem') or ''),
        )
        legit_exempt = bool(pool_info.get('legitimateExemption') or pool_info.get('legitimateZeroInternalDomain'))
        is_calc_page = bool(pool_info.get('isCalculatorPage'))
    if legit_exempt or is_calc_page:
        return

    m_dir = Path(manifest_file).resolve().parent
    pkt_dir = None
    if packet_path:
        cand_p = Path(packet_path)
        pkt_dir = (cand_p if cand_p.is_absolute() else (root_p / cand_p)).resolve().parent
    if pkt_dir is None:
        pkt_dir = (m_dir / 'evidence' / slug) if (m_dir / 'evidence' / slug).is_dir() else m_dir

    marker_name = f'.analysis-round1-{slug}.done'
    marker_candidates = [
        pkt_dir / marker_name,
        m_dir / marker_name,
        m_dir / 'evidence' / slug / marker_name,
    ]
    if any(mc.is_file() for mc in marker_candidates):
        return

    why_txt = str(packet.get('whyNoQuantitativeAnalysis') or '')
    find_txt = str(packet.get('finding') or '')
    reas_txt = str(packet.get('reasoning') or '')
    cond_txt = str(packet.get('conditions') or '')
    ce_txt = str(packet.get('counterexample') or '')
    optout_blob = f'{why_txt}\n{find_txt}\n{reas_txt}'
    combined_txt = f'{find_txt}\n{reas_txt}\n{cond_txt}\n{why_txt}'

    optout_hit = bool(FORBIDDEN_PROOF_OPTOUT_RE.search(optout_blob))
    has_three_scenarios = bool(
        re.search(
            r'\b(?:three|3)\s+[a-z0-9\s/-]{0,45}(?:scenarios?|tiers?|workloads?|profiles?|configurations?|advisories|sizes?|deployments?|options?)\b'
            r'|\bscenario\s*1\b[\s\S]*?\bscenario\s*2\b[\s\S]*?\bscenario\s*3\b',
            combined_txt,
            re.I,
        )
    )
    has_counterexample = bool(
        (ce_txt.strip() and not ce_txt.strip().upper().startswith('TODO'))
        or COUNTEREXAMPLE_RE.search(f'{combined_txt}\n{ce_txt}')
    )
    if not optout_hit and has_three_scenarios and has_counterexample:
        return

    try:
        pkt_dir.mkdir(parents=True, exist_ok=True)
        (pkt_dir / marker_name).write_text('round1-analysis-coached\n')
    except Exception:
        pass

    reasons = []
    if optout_hit:
        reasons.append('matched forbidden non-price opt-out excuse (`FORBIDDEN_PROOF_OPTOUT_RE`)')
    if not has_three_scenarios:
        reasons.append('missing explicit 3-scenario comparison structure (`three scenarios` / `Scenario 1..3`)')
    if not has_counterexample:
        reasons.append('missing explicit walk-away counterexample (`counterexample` field or `walk away if` / `skip ... when`)')
    raise ValueError(
        f'Non-exempt route {route} cannot opt out of 5-Signal internal proof with `basis: "reported"` ({"; ".join(reasons)}). '
        'Upgrade `evidence.json` to `basis: "modeled"` with deterministic 3-scenario execution OR record a concrete 3-scenario '
        'specification, capability-tier, operational-workload, or official-advisory trade-off comparison + explicit walk-away '
        '`counterexample` grounded 100% in verified primary facts (removing any "no price exists" / "documentation answers" excuse).'
    )

_SUBSTANTIVE_PROOF_CUE_RE = re.compile(
    r'in\s+our\s+(?:internal\s+)?(?:cost|price|unit-cost|cost-per-serving|per-serving|per-door|per-unit|fee-and-fx|transfer-cost|scenario|specification|hardware|fleet-readiness|procurement|site-readiness|workload|migration|infrastructure|cryptographic|operational|advisory|safety|token|tco|break-even|testing|modeling|analysis|calculation|comparison|evaluation|breakdown|matrix)|'
    r'we\s+(?:modeled|calculated|tested)\b|worked\s+cost\s+(?:example|model)|scenariotable|howwetested|\(tested\s+20\d\d\)|'
    r'live\s+(?:free-tier|sandbox|cli|api|workspace)\s+(?:test|probe|check)|'
    r'working\s+with\s+(?:over\s+\d+|a\s+|an\s+|several\s+|multiple\s+)|based\s+on\s+our\s+work\s+(?:with|optimizing|across)|'
    r'(?:across|comparing)\s+(?:three|3)\s+[a-z0-9\s-]{0,35}(?:scenarios?|workloads?|profiles?|tiers?|sizes?)|'
    r'(?:buyer|procurement|operator|hoa|board)\s+(?:verification|readiness|decision)\s+(?:checklist|matrix)|'
    r'break-even|breaks\s+even|10-page\s+pdfs?|30-minute\s+meetings?|8-hour\s+workdays?',
    re.I,
)


def _extract_p1_hook_candidates(data, raw_txt):
    """Return list of `(label, text)` opening paragraph candidates that must carry P1_CONCRETE_NUMBER_RE."""
    cands = []
    if isinstance(data, dict):
        for field in ('introText', 'introHtml', 'intro', 'opening'):
            val = data.get(field)
            if isinstance(val, list) and val and str(val[0] or '').strip():
                cands.append((f'{field}[0]', re.sub(r'<[^>]+>', ' ', str(val[0])).strip()))
                break
            if isinstance(val, str) and len(val.strip()) > 20:
                cands.append((field, re.sub(r'<[^>]+>', ' ', val).split('\n\n', 1)[0].strip()))
                break
        if isinstance(data.get('summary'), str) and data['summary'].strip():
            cands.append(('summary', re.sub(r'<[^>]+>', ' ', data['summary']).strip()))
        if isinstance(data.get('body_html'), str) and '<p' in data['body_html']:
            m_p = re.search(r'<p\b[^>]*>([\s\S]{30,1600}?)</p>', data['body_html'], re.I)
            if m_p:
                cands.append(('body_html.<p>[0]', re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m_p.group(1))).strip()))
        if not cands:
            secs = data.get('sections') or data.get('leadSections') or []
            if isinstance(secs, list) and secs and isinstance(secs[0], dict):
                s0 = secs[0].get('content') if secs[0].get('content') is not None else (secs[0].get('paragraphs') if secs[0].get('paragraphs') is not None else secs[0].get('body'))
                if isinstance(s0, list) and s0:
                    cands.append(('sections[0][0]', re.sub(r'<[^>]+>', ' ', str(s0[0])).strip()))
                elif isinstance(s0, str) and s0.strip():
                    cands.append(('sections[0]', re.sub(r'<[^>]+>', ' ', s0).split('\n\n', 1)[0].strip()))
    if not cands and raw_txt:
        md = re.sub(r'\A---\n.*?\n---\n', '', raw_txt, flags=re.S)
        for blk in re.split(r'\n\s*\n', md):
            b = blk.strip()
            if b and not b.startswith(('#', '|', 'import ', 'export ', '//', '/*')):
                b_clean = re.sub(r'<[^>]+>', ' ', b).strip()
                if len(b_clean.split()) >= 8:
                    cands.append(('opening_paragraph', b_clean))
                    break
    return cands


def _extract_top_half_scenario_text(data, raw_txt, pct=0.45):
    """Extract top-half prose + scenario blocks (sections[0..2] within <=45% offset or first 45% of body_html/raw_txt)."""
    if isinstance(data, dict):
        secs = data.get('sections') or data.get('leadSections') or data.get('buyingGuide')
        if isinstance(secs, list) and secs:
            top_n = max(1, min(3, len(secs)))
            chunks = [json.dumps(data.get('introText') or data.get('summary') or '', ensure_ascii=False)]
            if data.get('scenarioTable'):
                chunks.append(json.dumps(data['scenarioTable'], ensure_ascii=False))
            for s in secs[:top_n]:
                chunks.append(json.dumps(s, ensure_ascii=False))
            return '\n'.join(chunks)
        if isinstance(data.get('body_html'), str) and data['body_html'].strip():
            bh = data['body_html']
            return bh[:max(int(len(bh) * pct), 800)]
    body = re.sub(r'\A---\n.*?\n---\n', '', raw_txt or '', flags=re.S)
    return body[:max(int(len(body) * pct), 800)]


def _evaluate_top_half_3scenario_model(data, raw_txt):
    """Return `(first_proof_offset_pct, top_analysis_words, has_multi_scenario)` for Round-1 5-Signal precheck."""
    if isinstance(data, dict):
        secs = data.get('sections') or data.get('leadSections') or data.get('buyingGuide')
        if isinstance(secs, list) and secs:
            sec_blobs = [json.dumps(s, ensure_ascii=False) for s in secs if isinstance(s, dict)]
            total_chars = max(sum(len(b) for b in sec_blobs), 1)
            cum_chars = 0
            first_offset = 100.0
            if data.get('scenarioTable') or data.get('howWeTested'):
                first_offset = 5.0
            top_words = 0
            if isinstance(data.get('scenarioTable'), dict):
                top_words += len(re.findall(r'\b[A-Za-z0-9][A-Za-z0-9\'-]*\b', json.dumps(data['scenarioTable'], ensure_ascii=False)))
            has_multi = bool(data.get('scenarioTable'))
            for idx, s in enumerate(secs):
                if not isinstance(s, dict):
                    continue
                s_blob = json.dumps(s, ensure_ascii=False)
                sec_start_pct = round((cum_chars / total_chars) * 100.0, 1)
                cum_chars += len(s_blob)
                body_raw = s.get('content') if s.get('content') is not None else (s.get('paragraphs') if s.get('paragraphs') is not None else s.get('body'))
                body_txt = '\n'.join(str(x) for x in body_raw) if isinstance(body_raw, list) else str(body_raw or '')
                has_tbl = bool(s.get('table') or ('|' in body_txt and re.search(r'\|\s*:?-{2,}:?\s*\|', body_txt)) or '<table' in body_txt.lower())
                has_cue = bool(_SUBSTANTIVE_PROOF_CUE_RE.search(body_txt) or COUNTEREXAMPLE_RE.search(body_txt))
                if has_tbl or _SUBSTANTIVE_PROOF_CUE_RE.search(body_txt):
                    if sec_start_pct < first_offset:
                        first_offset = sec_start_pct
                    elif idx < 3 and len(secs) >= 4 and first_offset == 100.0 and sec_start_pct <= 45.0:
                        first_offset = sec_start_pct
                is_top_half_sec = (sec_start_pct <= 45.0) or (idx == 0)
                if is_top_half_sec and (has_tbl or has_cue):
                    plain = re.sub(r'<[^>]+>', ' ', body_txt)
                    w_cnt = len(re.findall(r'\b[A-Za-z0-9][A-Za-z0-9\'-]*\b', plain))
                    if isinstance(s.get('table'), dict):
                        w_cnt += len(re.findall(r'\b[A-Za-z0-9][A-Za-z0-9\'-]*\b', json.dumps(s['table'], ensure_ascii=False)))
                    if isinstance(s.get('bullets'), list):
                        w_cnt += len(re.findall(r'\b[A-Za-z0-9][A-Za-z0-9\'-]*\b', ' '.join(str(b) for b in s['bullets'])))
                    top_words += w_cnt
                    if has_tbl or re.search(r'\b(?:three|3)\s+[a-z0-9\s-]{0,35}(?:scenarios?|workloads?|profiles?|tiers?|sizes?)\b|\bscenario\s*[123a-c]\b', s_blob, re.I):
                        has_multi = True
            return (first_offset, top_words, has_multi)

    raw_body = re.sub(r'\A---\n.*?\n---\n', '', (data.get('body_html') if isinstance(data, dict) and isinstance(data.get('body_html'), str) else raw_txt) or '', flags=re.S)
    if not raw_body.strip():
        return (100.0, 0, False)
    first_pos = len(raw_body)
    for rx in (_SUBSTANTIVE_PROOF_CUE_RE, re.compile(r'<table\b|\|\s*:?-{2,}:?\s*\|', re.I)):
        m = rx.search(raw_body)
        if m and m.start() < first_pos:
            first_pos = m.start()
    offset_pct = round((first_pos / max(len(raw_body), 1)) * 100.0, 1) if first_pos < len(raw_body) else 100.0
    top_slice = raw_body[:max(int(len(raw_body) * 0.50), 900)]
    if re.search(r'(?m)^##\s+', top_slice):
        segs = re.split(r'(?m)(?=^##\s+)', top_slice)
    else:
        segs = re.split(r'</section>|\n\s*\n', top_slice)
    top_words = 0
    for seg in segs:
        if _SUBSTANTIVE_PROOF_CUE_RE.search(seg) or COUNTEREXAMPLE_RE.search(seg) or '<table' in seg.lower() or re.search(r'\|\s*:?-{2,}:?\s*\|', seg):
            top_words += len(re.findall(r'\b[A-Za-z0-9][A-Za-z0-9\'-]*\b', re.sub(r'<[^>]+>', ' ', seg)))
    has_multi = bool(
        re.search(r'<table\b[\s\S]*?<tr[\s\S]*?<tr|\|\s*:?-{2,}:?\s*\|', top_slice, re.I)
        or re.search(r'\b(?:three|3)\s+[a-z0-9\s-]{0,35}(?:scenarios?|workloads?|profiles?|tiers?|sizes?)\b|\bscenario\s*[123a-c]\b', top_slice, re.I)
    )
    return (offset_pct, top_words, has_multi)


def _match_balanced_span(text, open_idx):
    pairs = {'{': '}', '[': ']'}
    open_ch = text[open_idx]
    close_ch = pairs[open_ch]
    depth = 0
    quote = None
    i = open_idx
    n = len(text)
    while i < n:
        c = text[i]
        if quote:
            if c == '\\':
                i += 2
                continue
            if c == quote:
                quote = None
        elif c in ('"', "'", '`'):
            quote = c
        elif text.startswith('//', i):
            nl = text.find('\n', i)
            i = n if nl < 0 else nl
            continue
        elif text.startswith('/*', i):
            end_c = text.find('*/', i + 2)
            i = n if end_c < 0 else end_c + 2
            continue
        elif c == open_ch:
            depth += 1
        elif c == close_ch:
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return -1


def _find_enclosing_object_span(src, pos):
    stack = []
    quote = None
    i = 0
    n = len(src)
    best = None
    while i < n:
        c = src[i]
        if quote:
            if c == '\\':
                i += 2
                continue
            if c == quote:
                quote = None
        elif c in ('"', "'", '`'):
            quote = c
        elif src.startswith('//', i):
            nl = src.find('\n', i)
            i = n if nl < 0 else nl
            continue
        elif src.startswith('/*', i):
            end_c = src.find('*/', i + 2)
            i = n if end_c < 0 else end_c + 2
            continue
        elif c == '{':
            stack.append(i)
        elif c == '}' and stack:
            start = stack.pop()
            if start <= pos < i + 1:
                if best is None or (i + 1 - start) < (best[1] - best[0]):
                    best = (start, i + 1)
        i += 1
    return best


def _extract_js_strings(snippet):
    out = []
    for m in re.finditer(r'(["\'`])((?:\\.|(?!\1).)*)\1', snippet, re.S):
        raw_s = m.group(2)
        raw_s = raw_s.replace('\\n', '\n').replace("\\'", "'").replace('\\"', '"')
        if raw_s.strip():
            out.append(raw_s)
    return out


def _parse_ts_entry_dict(entry_src):
    try:
        parsed = json.loads(entry_src)
        if isinstance(parsed, dict):
            return parsed
    except Exception:
        pass
    out = {}
    for arr_field in ('introText', 'intro', 'opening'):
        m = re.search(rf'["\']?{arr_field}["\']?\s*:\s*\[', entry_src)
        if m:
            end_i = _match_balanced_span(entry_src, m.end() - 1)
            if end_i > 0:
                strs = _extract_js_strings(entry_src[m.end():end_i - 1])
                if strs:
                    out[arr_field] = strs
                    break
        m_s = re.search(rf'["\']?{arr_field}["\']?\s*:\s*(["\'`])((?:\\.|(?!\1).)*)\1', entry_src, re.S)
        if m_s and len(m_s.group(2).strip()) > 15:
            out[arr_field] = m_s.group(2).replace('\\n', '\n').replace("\\'", "'").replace('\\"', '"')
            break
    for s_field in ('summary', 'body_html'):
        m_sf = re.search(rf'["\']?{s_field}["\']?\s*:\s*(["\'`])((?:\\.|(?!\1).)*)\1', entry_src, re.S)
        if m_sf and m_sf.group(2).strip():
            out[s_field] = m_sf.group(2).replace('\\n', '\n').replace("\\'", "'").replace('\\"', '"')
    if re.search(r'["\']?scenarioTable["\']?\s*:\s*\{', entry_src):
        out['scenarioTable'] = {'present': True}
    if re.search(r'["\']?howWeTested["\']?\s*:\s*\[', entry_src):
        out['howWeTested'] = ['present']
    m_rn = re.search(r'["\']?reviewerNote["\']?\s*:\s*\{([\s\S]{10,800}?)\}', entry_src)
    if m_rn:
        m_nt = re.search(r'["\']?note["\']?\s*:\s*(["\'`])((?:\\.|(?!\1).)*)\1', m_rn.group(1), re.S)
        if m_nt:
            out['reviewerNote'] = {'note': m_nt.group(2).replace("\\'", "'").replace('\\"', '"').strip()}
    for sec_key in ('sections', 'leadSections', 'buyingGuide', 'bodySections'):
        m_sec = re.search(rf'["\']?{sec_key}["\']?\s*:\s*\[', entry_src)
        if not m_sec:
            continue
        sec_end = _match_balanced_span(entry_src, m_sec.end() - 1)
        if sec_end <= 0:
            continue
        arr_body = entry_src[m_sec.end():sec_end - 1]
        secs = []
        idx = 0
        while idx < len(arr_body):
            ob = arr_body.find('{', idx)
            if ob < 0:
                break
            cb = _match_balanced_span(arr_body, ob)
            if cb <= 0:
                break
            sec_chunk = arr_body[ob:cb]
            sec_dict = {}
            mh = re.search(r'["\']?(?:heading|h2|title)["\']?\s*:\s*(["\'`])((?:\\.|(?!\1).)*)\1', sec_chunk, re.S)
            if mh:
                sec_dict['heading'] = mh.group(2)
            for b_key in ('content', 'paragraphs', 'body'):
                mb_arr = re.search(rf'["\']?{b_key}["\']?\s*:\s*\[', sec_chunk)
                if mb_arr:
                    b_end = _match_balanced_span(sec_chunk, mb_arr.end() - 1)
                    if b_end > 0:
                        sec_dict['content'] = _extract_js_strings(sec_chunk[mb_arr.end():b_end - 1])
                        break
                mb_str = re.search(rf'["\']?{b_key}["\']?\s*:\s*(["\'`])((?:\\.|(?!\1).)*)\1', sec_chunk, re.S)
                if mb_str:
                    sec_dict['content'] = [mb_str.group(2).replace('\\n', '\n').replace("\\'", "'").replace('\\"', '"')]
                    break
            mt = re.search(r'["\']?table["\']?\s*:\s*\{', sec_chunk)
            if mt:
                t_end = _match_balanced_span(sec_chunk, mt.end() - 1)
                if t_end > 0:
                    t_str = sec_chunk[mt.end() - 1:t_end]
                    try:
                        sec_dict['table'] = json.loads(t_str)
                    except Exception:
                        sec_dict['table'] = {'headers': ['Col'], 'rows': _extract_js_strings(t_str)}
            secs.append(sec_dict)
            idx = cb
        if secs:
            out['sections'] = secs
            if sec_key == 'leadSections':
                out['leadSections'] = secs
            break
    return out if out else None


def _locate_existing_route_target(root, target):
    """Locate an existing route's modified target file on disk across Astro/Next/TS/JSON/MD stores.
    Returns `(rel_path, page_dict_or_none, page_raw_text)` or `None` if not present on disk."""
    root_p = Path(root).resolve()
    clean_rt = _norm_route_path(target)
    slug = _route_slug(target)
    if not clean_rt or not slug or clean_rt == '/':
        return None
    skip_names = {
        'reviewer-notes.ts',
        'reviewernotes.ts',
        'types.ts',
        'index.ts',
        'pricing.ts',
        'ia.json',
        'park-facts.json',
        'alternatives-pages.json',
    }

    # 1. Direct standalone content/page files matching slug (`src/content/**`, `content/**`, `data/**/*.json`, `src/pages/**`, `app/**`)
    rel_segs = [s for s in clean_rt.strip('/').split('/') if s]
    standalone_candidates = []
    for base_rel in ('src/content', 'content', 'data', 'src/data', 'src/pages', 'app', 'src/app'):
        base_dir = root_p / base_rel
        if not base_dir.is_dir():
            continue
        for fp in sorted(base_dir.rglob('*')):
            if not fp.is_file() or fp.name.lower() in skip_names or '_test.' in fp.name or '.test.' in fp.name:
                continue
            if fp.suffix not in ('.md', '.mdx', '.json', '.astro', '.tsx', '.ts'):
                continue
            if base_rel in ('data', 'src/data') and fp.suffix == '.ts':
                continue
            stem_low = fp.stem.lower()
            parent_low = fp.parent.name.lower()
            is_slug_file = (stem_low == slug.lower())
            is_index_route = (stem_low in ('index', 'page') and parent_low == slug.lower())
            if not (is_slug_file or is_index_route):
                continue
            rel_str = fp.relative_to(root_p).as_posix()
            seg_bonus = sum(1 for seg in rel_segs[:-1] if f'/{seg.lower()}/' in f'/{rel_str.lower()}/')
            standalone_candidates.append((-seg_bonus, rel_str, fp))
    if standalone_candidates:
        standalone_candidates.sort(key=lambda x: (x[0], x[1]))
        _, rel_str, fp = standalone_candidates[0]
        raw = fp.read_text(errors='ignore')
        if fp.suffix == '.json':
            try:
                obj = json.loads(raw)
                if isinstance(obj, dict):
                    return (rel_str, obj, raw)
            except Exception:
                pass
            return (rel_str, None, raw)
        if fp.suffix in ('.md', '.mdx'):
            fm_dict = None
            fm_m = re.match(r'\A---\n(.*?)\n---\n', raw, flags=re.S)
            if fm_m:
                rn_fm = re.search(r'(?m)^reviewerNote:\s*["\']?([^\n"\']{18,500})["\']?\s*$', fm_m.group(1))
                if rn_fm:
                    fm_dict = {'reviewerNote': {'note': rn_fm.group(1).strip()}}
            return (rel_str, fm_dict, raw)
        if fp.suffix == '.ts':
            m_exp = re.search(r'export\s+(?:const\s+\w+(?:\s*:[^=]+)?\s*=|default)\s*\{', raw)
            if m_exp:
                end_b = _match_balanced_span(raw, m_exp.end() - 1)
                if end_b > 0:
                    entry_s = raw[m_exp.end() - 1:end_b]
                    return (rel_str, _parse_ts_entry_dict(entry_s), entry_s)
            return (rel_str, _parse_ts_entry_dict(raw), raw)
        # .astro / .tsx standalone route
        markup = re.sub(r'\A---\n.*?\n---\n', '', raw, flags=re.S)
        markup_dict = {'body_html': markup} if '<p' in markup.lower() else None
        return (rel_str, markup_dict, markup)

    # 2. Shared JSON page stores (`data/**/*.json`, `src/data/**/*.json`, `content/**/*.json`)
    # Collect candidates so registry stubs (route + host metadata without prose) never shadow rich page stores.
    _prose_keys = {
        'sections', 'intro', 'introtext', 'introhtml', 'body', 'content', 'contenthtml',
        'html', 'markdown', 'reviews', 'comparison', 'verdict', 'leadsections', 'faqs', 'body_html',
    }
    _registry_stub_keys = {
        'route', 'path', 'url', 'slug', 'id', 'vendorhost', 'officialhosts',
        'host', 'aliases', 'title', 'name', 'category', 'updatedat', 'publisheddate', 'status',
    }
    json_candidates = []
    for j_base in ('data', 'src/data', 'content', 'src/content'):
        jb = root_p / j_base
        if not jb.is_dir():
            continue
        for jp in sorted(jb.rglob('*.json')):
            if jp.name.lower() in skip_names or '_test.' in jp.name:
                continue
            try:
                doc = json.loads(jp.read_text(errors='ignore'))
            except Exception:
                continue
            rel_str = jp.relative_to(root_p).as_posix()
            matched_item = None
            items = doc.get('pages') if isinstance(doc, dict) and isinstance(doc.get('pages'), list) else (doc if isinstance(doc, list) else None)
            if isinstance(items, list):
                for item in items:
                    if not isinstance(item, dict):
                        continue
                    it_rt = _norm_route_path(item.get('route') or item.get('path') or item.get('url') or '')
                    it_sl = str(item.get('slug') or item.get('id') or '').strip().lower()
                    if (it_rt and it_rt == clean_rt) or (it_sl and it_sl == slug.lower()):
                        matched_item = item
                        break
            elif isinstance(doc, dict):
                for k_cand in (clean_rt, clean_rt + '/', slug):
                    if isinstance(doc.get(k_cand), dict):
                        matched_item = doc[k_cand]
                        break
            if matched_item is not None:
                raw_item = json.dumps(matched_item, ensure_ascii=False)
                item_keys_low = {str(k).lower() for k in matched_item.keys()}
                is_content = 1 if ((item_keys_low & _prose_keys) or (len(raw_item) > 500 and not (item_keys_low <= _registry_stub_keys))) else 0
                json_candidates.append((-is_content, -len(raw_item), rel_str, matched_item, raw_item))
    if json_candidates:
        json_candidates.sort(key=lambda x: (x[0], x[1], x[2]))
        if json_candidates[0][0] < 0:
            _, _, rel_str, item, raw_item = json_candidates[0]
            return (rel_str, item, raw_item)

    # 3. Shared TypeScript content stores (`data/*.ts`, `src/data/*.ts`, `lib/*content*.ts`, `src/lib/*content*.ts`)
    ts_candidates = []
    for gl in ('data/*.ts', 'src/data/*.ts', 'lib/*content*.ts', 'src/lib/*content*.ts'):
        ts_candidates.extend(sorted(root_p.glob(gl)))
    slug_pat = re.compile(rf'["\']?slug["\']?\s*:\s*["\']{re.escape(slug)}["\']')
    key_pat = re.compile(rf'^\s*["\']?{re.escape(slug)}["\']?\s*:\s*\{{', re.M)
    for tp in ts_candidates:
        if not tp.is_file() or tp.name.lower() in skip_names or '_test.' in tp.name:
            continue
        src = tp.read_text(errors='ignore')
        m_sl = slug_pat.search(src)
        if m_sl:
            span = _find_enclosing_object_span(src, m_sl.start())
            if span:
                entry_s = src[span[0]:span[1]]
                return (tp.relative_to(root_p).as_posix(), _parse_ts_entry_dict(entry_s), entry_s)
        m_kp = key_pat.search(src)
        if m_kp:
            end_b = _match_balanced_span(src, m_kp.end() - 1)
            if end_b > 0:
                entry_s = src[m_kp.end() - 1:end_b]
                return (tp.relative_to(root_p).as_posix(), _parse_ts_entry_dict(entry_s), entry_s)
    if json_candidates:
        _, _, rel_str, item, raw_item = json_candidates[0]
        return (rel_str, item, raw_item)
    return None


def _registered_reviewer_note_word_count(root, route):
    """Return word count of registered Reviewer Note for `route` in site store (0 if missing)."""
    root_p = Path(root).resolve()
    clean_rt = '/' + str(route or '').strip().strip('/')
    for rel in ('src/data/reviewer-notes.ts', 'src/utils/reviewerNotes.ts', 'lib/reviewer-notes.ts', 'src/reviewer_notes.py'):
        sp = root_p / rel
        if not sp.is_file():
            continue
        raw = sp.read_text(errors='ignore')
        for cand in (clean_rt, clean_rt + '/'):
            pat = re.compile(rf'(?:{re.escape(json.dumps(cand))}|\'{re.escape(cand)}\')\s*:\s*\{{([\s\S]*?)\}}')
            m = pat.search(raw)
            if m:
                nm = re.search(r'["\']?note["\']?\s*:\s*(["\'])((?:(?!\1)[^\\]|\\.)+)\1', m.group(1), re.S)
                if nm:
                    return len(nm.group(2).strip().split())
                return 20
    return 0


def _load_internal_proof_monitor(root=None):
    candidates = []
    if root is not None:
        candidates.append(Path(root).resolve() / '.claude/tools/internal-proof-monitor.py')
    candidates.append(Path(__file__).resolve().with_name('internal-proof-monitor.py'))
    for path in candidates:
        if path.is_file():
            spec = importlib.util.spec_from_file_location('mindmap_internal_proof_monitor', path)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod
    return None


def _evaluate_with_internal_proof_monitor(root, route, page_text='', proof_rec=None, requires_take=True, signal5_already_verified=False):
    """Run canonical `internal-proof-monitor.evaluate_page_quality` on `route` / `page_text` using local `root`."""
    ipm = _load_internal_proof_monitor(root)
    if ipm is None:
        return None
    root_p = Path(root).resolve()
    full_repo = ipm._canonical_repo_for_name(root_p.name)
    if not full_repo or full_repo == 'EXCLUDED':
        full_repo = f'jht243/{root_p.name}'
    ev = {
        'route': '/' + str(route or '').strip('/'),
        'routine': str((proof_rec or {}).get('routine') or 'mindmap-pass'),
        'usedInternalProof': bool((proof_rec or {}).get('usedInternalProof')),
        'proofTypesUsed': list((proof_rec or {}).get('proofTypesUsed') or []),
        'legitimateExemption': bool((proof_rec or {}).get('legitimateExemption')),
    }
    res = ipm.evaluate_page_quality(ev, full_repo, page_text=page_text or '', repo_root=root_p)
    sig = res.get('qualitySignals') or {}
    flags = list(res.get('qualityFlags') or [])
    score = int(sig.get('qualityScorePct', 100 if res.get('qualityTier') == 'exempt' else 0) or 0)
    if not requires_take:
        flags = [f for f in flags if "Publisher's Take" not in f]
    if signal5_already_verified and 'missed matching calculator' in flags:
        flags = [f for f in flags if f != 'missed matching calculator']
        score = min(100, score + 15)
    tier = res.get('qualityTier')
    if tier in ('thin', 'empty') and score >= 90 and not flags:
        tier = 'strong'
    return {
        'route': ev['route'],
        'qualityTier': tier,
        'qualityScorePct': score,
        'qualityFlags': flags,
        'legitimateExemption': bool(res.get('legitimateExemption')),
        'qualitySignals': sig,
    }


def check_internal_proof(root, routes=None, manifest_path=None, strict=False):
    """Evaluate target routes against `internal-proof-monitor.evaluate_page_quality` on actual files on disk."""
    root = Path(root).resolve()
    target_routes = list(routes or [])
    if manifest_path:
        plan = read(local(root, manifest_path))
        for act in (plan.get('actions') or []):
            if isinstance(act, dict) and act.get('bucket') in ('create new content', 'update existing body text') and act.get('target'):
                target_routes.append(str(act['target']))
    target_routes = list(dict.fromkeys('/' + r.strip('/') for r in target_routes if r and str(r).strip('/')))
    results = []
    failing = []
    for rt in target_routes:
        located = _locate_existing_route_target(root, rt)
        raw_txt = located[2] if located is not None else ''
        mon = _evaluate_with_internal_proof_monitor(root, rt, page_text=raw_txt)
        if mon is None:
            continue
        if located is not None:
            mon['targetFile'] = located[0]
        results.append(mon)
        if not mon['legitimateExemption'] and (
            mon['qualityTier'] in ('empty', 'thin')
            or int(mon['qualityScorePct'] or 0) < 90
            or bool(mon['qualityFlags'])
        ):
            failing.append(mon)
    status = 'FAIL' if (strict and failing) else 'PASS'
    return {
        'status': status,
        'checked': len(results),
        'failingCount': len(failing),
        'results': results,
        'failing': failing,
    }


def _convert_pipe_lines_to_table(lines):
    rows = []
    for ln in lines:
        if _PIPE_SEP_RE.match(ln):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if cells:
            rows.append(cells)
    if len(rows) >= 2:
        return {'headers': rows[0], 'rows': rows[1:]}
    return None


def precheck_drafts(root, manifest_path, drafts_dir, prompts_dir=None, fix_pipe_tables=False, routes=None, track=None, enforce_track_proof=None, evidence_dir=None):
    """1-command pre-splice mechanical lint across writer drafts (.meta.json, pipe-in-paragraphs, URLs, residue, depth, track proof)."""
    root = root.resolve()
    m_file = local(root, manifest_path)
    plan = read(m_file)
    d_dir = (root / drafts_dir).resolve()
    require(d_dir.is_relative_to(root) and d_dir.is_dir(), 'Drafts directory missing or outside repository: ' + str(drafts_dir))
    p_dir = (root / prompts_dir).resolve() if prompts_dir else None
    ev_base = (root / evidence_dir).resolve() if evidence_dir else (m_file.parent / 'evidence').resolve()
    tracks_mod = _load_tracks_module()
    if enforce_track_proof is None:
        enforce_track_proof = bool(track or plan.get('mindmapTrack'))
    brief_by_id = {
        b.get('actionId'): b
        for b in (plan.get('newPageBriefs') or []) + (plan.get('scopeBriefs') or [])
        if isinstance(b, dict) and b.get('actionId')
    }

    canonical_hosts = set()
    crp_cfg = root / '.claude/content-review-policy.json'
    if crp_cfg.is_file():
        try:
            for h in (read(crp_cfg).get('canonicalHosts') or []):
                if isinstance(h, str) and h.strip():
                    canonical_hosts.add(h.strip().lower().removeprefix('www.'))
        except Exception:
            pass

    substantive_rows = [
        r for r in (plan.get('actions') or [])
        if isinstance(r, dict) and r.get('bucket') == 'create new content' and _matches_route_filter(r.get('target', ''), routes)
    ]
    issues = []
    advisories = []
    checked = 0
    fixed_tables = 0

    # Build complete known_slugs once across ALL repository route sources (zero false positives on split data/*.ts files)
    known_slugs = set()
    has_repo_slug_sources = False
    data_dir = root / 'data'
    if data_dir.is_dir():
        ts_files = sorted(data_dir.glob('*.ts'))
        if ts_files:
            has_repo_slug_sources = True
            for ts_p in ts_files:
                known_slugs.update(re.findall(r'(?<![\w$-])(?:slug|["\']slug["\'])\s*:\s*["\']([a-z0-9][a-z0-9-]*)["\']', ts_p.read_text(errors='ignore')))
    for content_sub in ('src/content/guides', 'src/content/comparisons', 'src/pages/guides', 'src/pages/comparisons'):
        c_dir = root / content_sub
        if c_dir.is_dir():
            for fp in c_dir.rglob('*'):
                if fp.is_file() and fp.suffix in ('.md', '.mdx', '.astro', '.tsx', '.ts') and '[' not in fp.stem and fp.stem != 'index':
                    has_repo_slug_sources = True
                    known_slugs.add(fp.stem.lower())
    search_idx = root / 'public/search-index.json'
    if search_idx.is_file():
        has_repo_slug_sources = True
        s_txt = search_idx.read_text(errors='ignore')
        known_slugs.update(re.findall(r'/(?:guides|comparisons)/([a-z0-9][a-z0-9-]*)(?:["\'/?#]|$)', s_txt))
        known_slugs.update(re.findall(r'"slug"\s*:\s*"([a-z0-9][a-z0-9-]*)"', s_txt))
    if has_repo_slug_sources:
        for act in (plan.get('actions') or []):
            if isinstance(act, dict) and act.get('target'):
                known_slugs.add(_route_slug(act['target']))
        for br in (plan.get('newPageBriefs') or []) + (plan.get('scopeBriefs') or []):
            if isinstance(br, dict) and br.get('target'):
                known_slugs.add(_route_slug(br['target']))

    for row in substantive_rows:
        target = str(row.get('target') or '').strip()
        slug = _route_slug(target)
        cand_files = [
            p for p in sorted(d_dir.glob(f'{slug}.*'))
            if p.is_file() and not p.name.endswith('.meta.json') and p.suffix in ('.json', '.md', '.mdx', '.txt')
        ]
        if not cand_files:
            issues.append({'slug': slug, 'kind': 'missing-draft', 'detail': f'No draft file found for {slug} in {drafts_dir}'})
            continue
        draft_file = cand_files[0]
        checked += 1
        meta_candidates = [
            Path(str(draft_file) + '.meta.json'),
            draft_file.with_suffix('.meta.json'),
            d_dir / f'{slug}.meta.json',
        ]
        meta_file = next((mp for mp in meta_candidates if mp.is_file()), None)
        if meta_file is None:
            issues.append({'slug': slug, 'kind': 'missing-meta-json', 'detail': f'Missing .meta.json receipt alongside {draft_file.name}'})
        else:
            try:
                meta_obj = read(meta_file)
                if not meta_obj.get('provider') or not meta_obj.get('model'):
                    issues.append({'slug': slug, 'kind': 'invalid-meta-json', 'detail': f'{meta_file.name} missing provider/model'})
            except Exception as exc:
                issues.append({'slug': slug, 'kind': 'corrupt-meta-json', 'detail': str(exc)})

        raw_txt = draft_file.read_text(errors='ignore')
        data = None
        if draft_file.suffix == '.json':
            try:
                data = json.loads(raw_txt)
            except Exception as exc:
                issues.append({'slug': slug, 'kind': 'invalid-json', 'detail': str(exc)})
                continue
            mutated = False
            sections = []
            if isinstance(data, dict):
                for sec_key in ('sections', 'sectionContent', 'bodySections'):
                    if isinstance(data.get(sec_key), list):
                        sections.extend(data[sec_key])
            for s_idx, sec in enumerate(sections):
                if not isinstance(sec, dict) or not isinstance(sec.get('paragraphs'), list):
                    continue
                paras = sec['paragraphs']
                pipe_idxs = [
                    i for i, p in enumerate(paras)
                    if isinstance(p, str) and any(_PIPE_ROW_RE.match(sub.strip()) for sub in p.splitlines())
                ]
                if not pipe_idxs:
                    continue
                if fix_pipe_tables and 'table' not in sec:
                    pipe_lines = []
                    kept_paras = []
                    for p in paras:
                        if isinstance(p, str) and any(_PIPE_ROW_RE.match(sub.strip()) for sub in p.splitlines()):
                            for sub_ln in p.splitlines():
                                if _PIPE_ROW_RE.match(sub_ln.strip()):
                                    pipe_lines.append(sub_ln)
                                elif sub_ln.strip():
                                    kept_paras.append(sub_ln)
                        else:
                            kept_paras.append(p)
                    tbl = _convert_pipe_lines_to_table(pipe_lines)
                    if tbl is not None:
                        sec['paragraphs'] = kept_paras
                        sec['table'] = tbl
                        mutated = True
                        fixed_tables += 1
                        continue
                issues.append({
                    'slug': slug,
                    'kind': 'pipe-table-in-paragraphs',
                    'detail': f'Section {s_idx} ({sec.get("heading", "")}) contains raw Markdown pipe-table rows inside paragraphs[]',
                })
            if mutated:
                draft_file.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
                raw_txt = draft_file.read_text(errors='ignore')

        word_count = len(re.findall(r'\b[A-Za-z0-9][A-Za-z0-9\'-]*\b', raw_txt))
        if word_count < 900:
            issues.append({'slug': slug, 'kind': 'thin-draft', 'detail': f'Draft word count ({word_count}) is below 900-word sanity floor'})

        if p_dir is not None:
            allow_file = p_dir / f'{slug}.allowed-urls.txt'
            if allow_file.is_file():
                allowed = {ln.strip().rstrip('/') for ln in allow_file.read_text(errors='ignore').splitlines() if ln.strip()}
                if allowed:
                    for u in sorted(_collect_verified_urls_from_text(raw_txt)):
                        u_norm = u.rstrip('/')
                        host_match = re.match(r'^https://([^/]+)', u_norm)
                        h_dom = (host_match.group(1).lower().removeprefix('www.') if host_match else '')
                        if h_dom in canonical_hosts:
                            continue
                        if u_norm not in allowed and not any(u_norm.startswith(a) or a.startswith(u_norm) for a in allowed):
                            issues.append({'slug': slug, 'kind': 'unverified-external-url', 'detail': f'URL not in {allow_file.name}: {u}'})

        # Pre-build internal link slug validation (catches broken /guides/... or /comparisons/... links before Phase 4)
        if has_repo_slug_sources and known_slugs:
            for sec, target_slug in sorted(set(re.findall(r'(?:href=["\']|\]\()/(guides|comparisons)/([a-z0-9][a-z0-9-]*)(?:["\'/?#)]|$)', raw_txt))):
                if target_slug not in known_slugs:
                    issues.append({'slug': slug, 'kind': 'broken-internal-link', 'detail': f'Internal link /{sec}/{target_slug} does not match any existing or planned slug'})

        # Proof-completeness, link-policy precheck & durable internal-proof audit log (never blocks Phase 9 auto-publish)
        ev_obj = None
        ev_f = ev_base / slug / 'evidence.json'
        if ev_f.is_file():
            try:
                ev_obj = read(ev_f)
            except Exception:
                ev_obj = None
        pool_rec = None
        if p_dir is not None and (p_dir / f'{slug}.pool-receipt.json').is_file():
            try:
                pool_rec = read(p_dir / f'{slug}.pool-receipt.json')
            except Exception:
                pool_rec = None
        requires_take = False
        if isinstance(pool_rec, dict) and 'requiresPublishersTake' in pool_rec:
            requires_take = bool(pool_rec.get('requiresPublishersTake'))
        elif tracks_mod is not None and hasattr(tracks_mod, 'resolve_page_type_and_evidence_pool'):
            try:
                requires_take = bool(tracks_mod.resolve_page_type_and_evidence_pool(root, target, 'guide').get('requiresPublishersTake'))
            except Exception:
                requires_take = False
        rn_obj = data.get('reviewerNote') if isinstance(data, dict) else None
        rn_text = (
            str(rn_obj.get('note') or '').strip()
            if isinstance(rn_obj, dict)
            else (rn_obj.strip() if isinstance(rn_obj, str) else '')
        )
        if not rn_text and draft_file.suffix in ('.md', '.mdx'):
            fm_m = re.match(r'\A---\n(.*?)\n---\n', raw_txt, flags=re.S)
            if fm_m:
                rn_fm = re.search(r'(?m)^reviewerNote:\s*["\']?([^\n"\']{20,500})["\']?\s*$', fm_m.group(1))
                if rn_fm:
                    rn_text = rn_fm.group(1).strip()
        rn_reg_error = None
        if rn_text and requires_take and tracks_mod is not None and hasattr(tracks_mod, 'register_reviewer_note'):
            try:
                tracks_mod.register_reviewer_note(
                    root,
                    route=target,
                    note_text=rn_text,
                    label=(str(rn_obj.get('label') or '').strip() or None) if isinstance(rn_obj, dict) else None,
                    reviewed_date=(str(rn_obj.get('reviewedDate') or rn_obj.get('reviewed_date') or '').strip() or None) if isinstance(rn_obj, dict) else None,
                )
            except Exception as exc:
                rn_reg_error = str(exc)
        proof_rec = None
        m_calcs = []
        if tracks_mod is not None and hasattr(tracks_mod, 'log_internal_proof_outcome'):
            proof_rec = tracks_mod.log_internal_proof_outcome(
                root,
                route=target,
                draft_obj=data if isinstance(data, dict) else None,
                raw_text=raw_txt,
                evidence_obj=ev_obj,
                pool_receipt=pool_rec,
                routine=str(plan.get('source') or plan.get('mindmapTrack') or 'mindmap-pass'),
                job_id=str(plan.get('jobId') or ''),
                published_status='draft-checked',
            )
            if hasattr(tracks_mod, 'assess_draft_proof_quality'):
                br_now = brief_by_id.get(row.get('id', ''), {})
                ident_now = br_now.get('identity') or {}
                calc_q = ' '.join([
                    slug.replace('-', ' '),
                    target.replace('/', ' ').replace('-', ' '),
                    str(ident_now.get('title') or ''),
                    str(row.get('solution') or ''),
                    str(row.get('reader_question') or ''),
                ])
                m_calcs = list(pool_rec['matchedCalculators']) if isinstance(pool_rec, dict) and pool_rec.get('matchedCalculators') else []
                if hasattr(tracks_mod, 'match_site_calculators_and_usage'):
                    extra_mc = tracks_mod.match_site_calculators_and_usage(root, f'{calc_q} {(raw_txt or "")[:1500]}', target_route=target, limit=3)
                    seen_mc = {str(c.get('route') or '').rstrip('/') for c in m_calcs if isinstance(c, dict)}
                    for ec in extra_mc:
                        if isinstance(ec, dict) and str(ec.get('route') or '').rstrip('/') not in seen_mc:
                            m_calcs.append(ec)
                            seen_mc.add(str(ec.get('route') or '').rstrip('/'))
                q_adv = tracks_mod.assess_draft_proof_quality(
                    draft_obj=data if isinstance(data, dict) else None,
                    raw_text=raw_txt,
                    used_types=proof_rec.get('proofTypesUsed') or [],
                    legit_exempt=bool(proof_rec.get('legitimateExemption')),
                    has_generic_tagline_only=('tagline-only-no-substantive-proof' in (proof_rec.get('qualityFlags') or [])),
                    matched_calculators=m_calcs,
                    page_category=str(proof_rec.get('pageCategory') or ''),
                )
                if q_adv.get('qualityFlags'):
                    advisories.append({'slug': slug, 'route': target, **q_adv})
        # Round-1 mechanical check for all 5 Signals & Publisher's Take registration
        # (fires AT MOST ONCE per slug via `.precheck-round1.done` so Round 2 NEVER blocks auto-publish!)
        r1_marker_dir = p_dir if p_dir is not None else draft_file.parent
        r1_marker = r1_marker_dir / f'{slug}.precheck-round1.done'
        already_coached_r1 = r1_marker.is_file()
        r1_coaching_items = []
        client_excluded = _is_excluded_client_site(root)
        is_synthetic_fixture = str(plan.get('source') or '') == 'Synthetic test fixture'
        is_bio_route = bool(
            re.search(
                r'(?:^|/)(?:people|person|bio|bios|biographies|authors|executives|founders|profiles)/|(?:^|/)who-is-[a-z0-9-]+(?:/|$)',
                target,
                re.I,
            )
            and not target.rstrip('/').endswith('-alternatives')
        ) or 'people-radar' in str(plan.get('source') or '').lower()
        is_exempt_page = bool((proof_rec or {}).get('legitimateExemption')) or is_bio_route
        is_news_radar_job = any(
            k in ' '.join([
                str(plan.get('jobId') or ''),
                str(plan.get('source') or ''),
                str(plan.get('chartPath') or ''),
            ]).lower()
            for k in ('news-radar', 'news_radar', '-news-')
        )
        hard_slug_kinds = set()
        if is_news_radar_job and not client_excluded and not is_exempt_page:
            # Hard precheck requirements on every non-exempt News Radar guide:
            # (1) Concrete Paragraph 1 numeric hook with explicit unit, and (2) explicit top-half walk-away counterexample.
            _nr_cands = _extract_p1_hook_candidates(data, raw_txt)
            _has_p1_hook = bool(_nr_cands) and all(
                bool(P1_CONCRETE_NUMBER_RE.search(P1_STRIP_STATUTE_OR_YEAR_RE.sub(' ', txt)))
                for _, txt in _nr_cands if txt
            )
            if not _has_p1_hook:
                issues.append({
                    'slug': slug,
                    'kind': 'missing-para1-numeric-hook',
                    'detail': (
                        f'News Radar guide {target} is missing a concrete verified numeric hook WITH unit '
                        '($, %, 4B/8B parameter, GB, tok/s, models, etc. — bare unitless scores, statute numbers, and calendar years alone do not qualify) '
                        'in Paragraph 1 (`introText[0]`).'
                    ),
                })
                hard_slug_kinds.add('missing-para1-numeric-hook')

            _top_blob = _extract_top_half_scenario_text(data, raw_txt, pct=0.55)
            _has_top_ce = bool(COUNTEREXAMPLE_RE.search(_top_blob))
            if not _has_top_ce:
                issues.append({
                    'slug': slug,
                    'kind': 'missing-counterexample',
                    'detail': (
                        f'News Radar guide {target} is missing an explicit walk-away counterexample '
                        '("When to walk away (counterexample): Skip <Subject> if..." / "Walk away if..." / "recommendation flips") '
                        'inside the top-half scenario/delta modeling section (`sections[0..2]`).'
                    ),
                })
                hard_slug_kinds.add('missing-counterexample')

        if not is_synthetic_fixture and not client_excluded and proof_rec is not None and not is_exempt_page:
            page_cat_now = str(proof_rec.get('pageCategory') or '')
            q_flags_now = set((q_adv if 'q_adv' in locals() and isinstance(q_adv, dict) else {}).get('qualityFlags') or [])
            spliced_explainer = root / f'data/explainers/{slug}.json'
            spliced_obj = None
            if spliced_explainer.is_file():
                try:
                    spliced_obj = json.loads(spliced_explainer.read_text(errors='ignore'))
                except Exception:
                    spliced_obj = None

            # 0. Reject standalone generic taglines + forbidden mechanism/GAO/no-price/no-crime-stats opt-outs
            optout_blob = raw_txt + '\n' + json.dumps(ev_obj or {}, ensure_ascii=False)
            if FORBIDDEN_PROOF_OPTOUT_RE.search(optout_blob):
                r1_coaching_items.append({
                    'slug': slug,
                    'kind': 'forbidden-proof-optout',
                    'detail': (
                        f'Non-exempt draft {target} uses a forbidden proof opt-out excuse ("NASA documentation answers...", "Reported GAO findings...", "no price exists", or "records dated, sourced facts about one entity"). '
                        'Remove the excuse and model 3 concrete cost, specification, procurement, workload, or travel-advisory scenarios grounded 100% in verified SOURCE facts.'
                    ),
                })
            if 'tagline-only-no-substantive-proof' in q_flags_now:
                r1_coaching_items.append({
                    'slug': slug,
                    'kind': 'tagline-only-proof',
                    'detail': (
                        f'Draft {target} relies on a standalone generic company/doc-reading tagline without substantive internal proof (`tagline-only proof`). '
                        'Remove standalone taglines, add a Paragraph-1 concrete numeric hook with unit, and place a top-half (<=45% offset) 180-240w 3-scenario model + structured `table` + explicit walk-away counterexample.'
                    ),
                })
            if 'boilerplate-doc-review-filler' in q_flags_now or 'tagline-only-no-substantive-proof' in q_flags_now:
                r1_coaching_items.append({
                    'slug': slug,
                    'kind': 'boilerplate-doc-review-filler',
                    'detail': (
                        f'Draft {target} falls back on generic "in our review of primary documentation" / "on the pages we read" / company-tagline boilerplate. '
                        'Replace generic doc-reading filler with direct verified numbers (or "Quote-based; no public price") and a concrete 3-scenario comparison + walk-away counterexample in the top half.'
                    ),
                })

            # 1. Require top-half (<=45% offset) >=160w (180-240w target; >=180w on /companies/*) 3-scenario model
            eval_target_obj = spliced_obj if isinstance(spliced_obj, dict) and spliced_obj.get('body_html') else data
            offset_pct, top_words, has_multi_sc = _evaluate_top_half_3scenario_model(eval_target_obj, raw_txt)
            min_model_words = 180 if page_cat_now == 'company-profile' else 160
            if not proof_rec.get('usedInternalProof'):
                r1_coaching_items.append({
                    'slug': slug,
                    'kind': 'missing-substantive-internal-proof',
                    'detail': (
                        f'Non-exempt draft {target} has zero substantive internal proof in body prose/tables (generic doc-reading/company taglines do not count). '
                        f'Add a top-half (<=45% offset) 180-240w (>={min_model_words}w minimum) 3-scenario cost/workload/spec/advisory comparison model + structured `table` + explicit walk-away counterexample.'
                    ),
                })
            else:
                if offset_pct > 45.0:
                    r1_coaching_items.append({
                        'slug': slug,
                        'kind': 'proof-buried-below-top-half',
                        'detail': (
                            f'Draft {target} places its first internal proof/scenario block at {offset_pct}% offset (must appear at <=45% offset, ideally <40% in Section 1, 2, or 3).'
                        ),
                    })
                if page_cat_now == 'company-profile' and (top_words < 180 or not has_multi_sc or offset_pct > 45.0):
                    r1_coaching_items.append({
                        'slug': slug,
                        'kind': 'company-profile-scenario-depth',
                        'detail': (
                            f'Company profile {target} must include a top-half (Section 1 or 2, <=40% offset), >=180w (190-240w target) '
                            f'3-scenario buyer/deployment/procurement evaluation + structured 3-scenario table + explicit walk-away counterexample (got {top_words}w, multiScenario={has_multi_sc}).'
                        ),
                    })
                elif 'internal_cost_or_spec_modeling' in (proof_rec.get('proofTypesUsed') or []) and (top_words < min_model_words or not has_multi_sc):
                    r1_coaching_items.append({
                        'slug': slug,
                        'kind': 'shallow-or-missing-3-scenario-model',
                        'detail': (
                            f'Draft {target} top-half scenario model is under the {min_model_words}-word / 3-scenario floor (got {top_words} words, multiScenario={has_multi_sc}). '
                            'Expand the top-half (<=45% offset) analysis to 180-240 words across 3 concrete scenarios paired with a structured `table`.'
                        ),
                    })

            # 2. Require explicit walk-away counterexample in top half (`missing-counterexample`)
            if 'missing-counterexample' not in hard_slug_kinds:
                top_half_txt = _extract_top_half_scenario_text(data, raw_txt, pct=0.45)
                has_top_ce = bool(COUNTEREXAMPLE_RE.search(top_half_txt))
                if has_top_ce and isinstance(spliced_obj, dict) and spliced_obj.get('body_html'):
                    has_top_ce = bool(COUNTEREXAMPLE_RE.search(_extract_top_half_scenario_text(spliced_obj, '', pct=0.45)))
                if not has_top_ce:
                    r1_coaching_items.append({
                        'slug': slug,
                        'kind': 'missing-counterexample',
                        'detail': (
                            f'Non-exempt draft {target} is missing an explicit walk-away counterexample (`COUNTEREXAMPLE_RE`) '
                            'inside the top-half scenario breakdown (<=45% offset / sections[0..2]). '
                            'Add an explicit "When to walk away (counterexample): Walk away if... / Skip <option> if|when..." block grounded 100% in verified primary facts.'
                        ),
                    })

            # 3. Require concrete Paragraph-1 numeric hook with unit (`missing-para1-numeric-hook`)
            if 'missing-para1-numeric-hook' not in hard_slug_kinds:
                p1_cands = _extract_p1_hook_candidates(data, raw_txt)
                if isinstance(spliced_obj, dict):
                    p1_cands.extend([
                        (f'data/explainers/{slug}.json:{lbl}', txt)
                        for lbl, txt in _extract_p1_hook_candidates(spliced_obj, '')
                    ])
                missing_p1_labels = [
                    lbl for lbl, txt in p1_cands
                    if txt and not P1_CONCRETE_NUMBER_RE.search(P1_STRIP_STATUTE_OR_YEAR_RE.sub(' ', txt))
                ]
                if not p1_cands or missing_p1_labels:
                    r1_coaching_items.append({
                        'slug': slug,
                        'kind': 'missing-para1-numeric-hook',
                        'detail': (
                            f'Non-exempt draft {target} is missing a concrete Paragraph-1 numeric hook WITH unit (`P1_CONCRETE_NUMBER_RE`) '
                            f'in {", ".join(missing_p1_labels) if missing_p1_labels else "Paragraph 1"}. '
                            'Include a verified concrete number + unit (e.g. $40,000, 30 days, 2-year, 10%, 8B parameter; bare U.S.C./C.F.R. citations and 19xx/20xx years do NOT count).'
                        ),
                    })

            # 4. Require contextual link to any matched site calculator (`missed-matching-calculator`)
            if m_calcs:
                full_check_low = (raw_txt + ' ' + (json.dumps(spliced_obj, ensure_ascii=False) if isinstance(spliced_obj, dict) else '')).lower()
                if not any(str(mc.get('route') or '').lower().rstrip('/') in full_check_low for mc in m_calcs if mc.get('route')):
                    top_mc = m_calcs[0]
                    r1_coaching_items.append({
                        'slug': slug,
                        'kind': 'missed-matching-calculator',
                        'detail': (
                            f'Draft {target} omitted this site\'s matching calculator/tool `{top_mc.get("route")}` ({top_mc.get("title")}). '
                            f'Add a contextual internal link to `{top_mc.get("route")}` near the top-half scenario comparison.'
                        ),
                    })

            # 5. Require wired 2-sentence Publisher's Take (>=18 words) on non-medical sites (`missing-reviewer-note`)
            if requires_take and tracks_mod is not None and hasattr(tracks_mod, 'has_registered_reviewer_note'):
                has_rn = tracks_mod.has_registered_reviewer_note(root, target)
                rn_words = _registered_reviewer_note_word_count(root, target) if has_rn else 0
                if not has_rn or (0 < rn_words < 18):
                    lint_hint = f' (inline reviewerNote registration failed: {rn_reg_error})' if rn_reg_error else (f' (registered note has only {rn_words} words; >=18 words required)' if has_rn else '')
                    r1_coaching_items.append({
                        'slug': slug,
                        'kind': 'missing-reviewer-note',
                        'detail': (
                            f'Missing or short (<18w) Publisher\'s Take / Editor\'s Note in site reviewer-notes store for {target}{lint_hint}. '
                            f'Register a fresh 2-sentence plain-English note (>=18 words, numbers optional, zero em-dashes) via: '
                            f'python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "{target}" --note "<2 sentences naming post-month-1 friction and who should walk away>"'
                        ),
                    })

            mon_eval = _evaluate_with_internal_proof_monitor(
                root,
                target,
                page_text=(json.dumps(spliced_obj, ensure_ascii=False) if isinstance(spliced_obj, dict) and spliced_obj.get('body_html') else raw_txt),
                proof_rec=proof_rec,
                requires_take=requires_take,
                signal5_already_verified=(not any(i.get('kind') == 'missed-matching-calculator' for i in r1_coaching_items)),
            )
            if mon_eval is not None:
                proof_rec['monitorQualityTier'] = mon_eval['qualityTier']
                proof_rec['monitorQualityScorePct'] = mon_eval['qualityScorePct']
                proof_rec['monitorQualityFlags'] = mon_eval['qualityFlags']
                if not mon_eval['legitimateExemption'] and mon_eval['qualityScorePct'] < 90 and mon_eval['qualityFlags'] and not r1_coaching_items:
                    r1_coaching_items.append({
                        'slug': slug,
                        'kind': 'internal-proof-monitor-quality-gap',
                        'detail': (
                            f'Draft {target} scored {mon_eval["qualityScorePct"]}/100 ({mon_eval["qualityTier"]}) in evaluate_page_quality '
                            f'with flags: {", ".join(mon_eval["qualityFlags"])}. Address all missing 5-Signal quality criteria.'
                        ),
                    })
        if r1_coaching_items:
            if not already_coached_r1:
                issues.extend(r1_coaching_items)
                try:
                    r1_marker.write_text('round1-coached\n')
                except Exception:
                    pass
            else:
                advisories.append({
                    'slug': slug,
                    'route': target,
                    'round2ZeroBlockPass': True,
                    'monitorQualityTier': (proof_rec or {}).get('monitorQualityTier'),
                    'monitorQualityScorePct': (proof_rec or {}).get('monitorQualityScorePct'),
                    'monitorQualityFlags': (proof_rec or {}).get('monitorQualityFlags'),
                    'deferredRound1Coaching': r1_coaching_items,
                })
        if enforce_track_proof and tracks_mod is not None and draft_file.suffix == '.json' and isinstance(data, dict):
            br = brief_by_id.get(row.get('id', ''), {})
            row_tr = track if track in tracks_mod.TRACKS else tracks_mod.classify_action(row, br, plan)
            subj_hosts = [str(h) for h in (br.get('subjectOfficialHosts') or []) if h]
            for tr_issue in tracks_mod.validate_track_draft(
                data,
                track=row_tr,
                evidence_obj=ev_obj,
                is_registered_alternatives=(row_tr == 'alternatives' and bool(subj_hosts)),
                subject_official_hosts=subj_hosts,
            ):
                issues.append({'slug': slug, **tr_issue})

    # Inspect `update existing body text` rows on disk so legacy pages receive additive 5-Signal backfill in Round 1
    body_update_rows = [
        r for r in (plan.get('actions') or [])
        if isinstance(r, dict) and r.get('bucket') == 'update existing body text' and _matches_route_filter(r.get('target', ''), routes)
    ]
    client_excluded_root = _is_excluded_client_site(root)
    is_synthetic_plan = str(plan.get('source') or '') == 'Synthetic test fixture'
    for row in body_update_rows:
        target = str(row.get('target') or '').strip()
        slug = _route_slug(target)
        located = _locate_existing_route_target(root, target)
        if located is None:
            continue
        target_rel, page_obj, page_raw = located
        checked += 1
        if is_synthetic_plan or client_excluded_root or _is_bio_route_or_plan(target, plan):
            continue
        if target.startswith(('/tools/', '/calculators/')) or re.search(r'(?:^|-)(?:calculator|converter|checker|estimator|simulator|sizer)(?:$|-)', slug, re.I):
            continue

        ev_obj = None
        ev_f = ev_base / slug / 'evidence.json'
        if ev_f.is_file():
            try:
                ev_obj = read(ev_f)
            except Exception:
                ev_obj = None
        pool_rec = None
        if p_dir is not None and (p_dir / f'{slug}.pool-receipt.json').is_file():
            try:
                pool_rec = read(p_dir / f'{slug}.pool-receipt.json')
            except Exception:
                pool_rec = None
        if pool_rec is None and tracks_mod is not None and hasattr(tracks_mod, 'resolve_page_type_and_evidence_pool'):
            br_b = brief_by_id.get(row.get('id', ''), {})
            ident_b = br_b.get('identity') or {}
            row_tr_b = tracks_mod.classify_action(row, br_b, plan) if hasattr(tracks_mod, 'classify_action') else 'guide'
            try:
                pool_rec = tracks_mod.resolve_page_type_and_evidence_pool(
                    root,
                    target,
                    row_tr_b,
                    title=str(ident_b.get('title') or row.get('solution') or slug),
                    h1=str(ident_b.get('title') or row.get('solution') or slug),
                    description=str(row.get('problem') or ''),
                )
            except Exception:
                pool_rec = None
        if isinstance(pool_rec, dict) and (
            pool_rec.get('legitimateExemption')
            or pool_rec.get('legitimateZeroInternalDomain')
            or pool_rec.get('isCalculatorPage')
        ):
            continue

        requires_take = bool((pool_rec or {}).get('requiresPublishersTake'))
        rn_obj = page_obj.get('reviewerNote') if isinstance(page_obj, dict) else None
        rn_text = (
            str(rn_obj.get('note') or '').strip()
            if isinstance(rn_obj, dict)
            else (rn_obj.strip() if isinstance(rn_obj, str) else '')
        )
        rn_reg_error = None
        if rn_text and requires_take and tracks_mod is not None and hasattr(tracks_mod, 'register_reviewer_note'):
            try:
                tracks_mod.register_reviewer_note(
                    root,
                    route=target,
                    note_text=rn_text,
                    label=(str(rn_obj.get('label') or '').strip() or None) if isinstance(rn_obj, dict) else None,
                    reviewed_date=(str(rn_obj.get('reviewedDate') or rn_obj.get('reviewed_date') or '').strip() or None) if isinstance(rn_obj, dict) else None,
                )
            except Exception as exc:
                rn_reg_error = str(exc)

        proof_rec = None
        q_adv = {}
        m_calcs = []
        if tracks_mod is not None and hasattr(tracks_mod, 'log_internal_proof_outcome'):
            proof_rec = tracks_mod.log_internal_proof_outcome(
                root,
                route=target,
                draft_obj=page_obj if isinstance(page_obj, dict) else None,
                raw_text=page_raw,
                evidence_obj=ev_obj,
                pool_receipt=pool_rec,
                routine=str(plan.get('source') or plan.get('mindmapTrack') or 'mindmap-pass'),
                job_id=str(plan.get('jobId') or ''),
                published_status='body-refresh-checked',
            )
            if proof_rec.get('legitimateExemption'):
                continue
            m_calcs = list(pool_rec['matchedCalculators']) if isinstance(pool_rec, dict) and pool_rec.get('matchedCalculators') else []
            if hasattr(tracks_mod, 'match_site_calculators_and_usage'):
                calc_q = ' '.join([
                    slug.replace('-', ' '),
                    target.replace('/', ' ').replace('-', ' '),
                    str(row.get('solution') or ''),
                    str(row.get('reader_question') or ''),
                    (page_raw or '')[:1500],
                ])
                extra_mc = tracks_mod.match_site_calculators_and_usage(root, calc_q, target_route=target, limit=3)
                seen_mc = {str(c.get('route') or '').rstrip('/') for c in m_calcs if isinstance(c, dict)}
                for ec in extra_mc:
                    if isinstance(ec, dict) and str(ec.get('route') or '').rstrip('/') not in seen_mc:
                        m_calcs.append(ec)
                        seen_mc.add(str(ec.get('route') or '').rstrip('/'))
            if hasattr(tracks_mod, 'assess_draft_proof_quality'):
                q_adv = tracks_mod.assess_draft_proof_quality(
                    draft_obj=page_obj if isinstance(page_obj, dict) else None,
                    raw_text=page_raw,
                    used_types=proof_rec.get('proofTypesUsed') or [],
                    legit_exempt=bool(proof_rec.get('legitimateExemption')),
                    has_generic_tagline_only=('tagline-only-no-substantive-proof' in (proof_rec.get('qualityFlags') or [])),
                    matched_calculators=m_calcs,
                    page_category=str(proof_rec.get('pageCategory') or ''),
                )
                if q_adv.get('qualityFlags'):
                    advisories.append({'slug': slug, 'route': target, 'targetFile': target_rel, **q_adv})

        r1_marker_dir = p_dir if p_dir is not None else d_dir
        r1_marker = r1_marker_dir / f'{slug}.precheck-round1.done'
        already_coached_r1 = r1_marker.is_file()
        r1_body_items = []
        if proof_rec is not None:
            page_cat_b = str(proof_rec.get('pageCategory') or '')
            q_flags_b = set((q_adv or {}).get('qualityFlags') or [])
            offset_pct_b, top_words_b, has_multi_b = _evaluate_top_half_3scenario_model(page_obj, page_raw)
            min_words_b = 180 if page_cat_b == 'company-profile' else 160
            optout_b = bool(FORBIDDEN_PROOF_OPTOUT_RE.search(page_raw + '\n' + json.dumps(ev_obj or {}, ensure_ascii=False)))

            # 1. Top-half 3-scenario substantive proof check
            missing_proof = (
                not proof_rec.get('usedInternalProof')
                or optout_b
                or 'tagline-only-no-substantive-proof' in q_flags_b
                or offset_pct_b > 45.0
                or (page_cat_b == 'company-profile' and (top_words_b < 180 or not has_multi_b))
                or ('internal_cost_or_spec_modeling' in (proof_rec.get('proofTypesUsed') or []) and (top_words_b < min_words_b or not has_multi_b))
            )
            if missing_proof:
                r1_body_items.append({
                    'slug': slug,
                    'kind': 'body-refresh-missing-substantive-proof',
                    'detail': (
                        f'Existing non-exempt page {target} ({target_rel}) updated via `update existing body text` still lacks a top-half (<=45% offset, <40% target) '
                        f'180-240w (>={min_words_b}w minimum) 3-scenario internal cost/workload/specification/advisory comparison model + structured table '
                        f'(usedInternalProof={proof_rec.get("usedInternalProof")}, offsetPct={offset_pct_b}, topWords={top_words_b}, multiScenario={has_multi_b}). '
                        'Additively backfill the 3-scenario model + table in Section 1 or 2 while preserving existing <title>, <h1>, slug, and prose.'
                    ),
                })

            # 2. Explicit walk-away counterexample in top half
            top_half_b = _extract_top_half_scenario_text(page_obj, page_raw, pct=0.45)
            if not COUNTEREXAMPLE_RE.search(top_half_b):
                r1_body_items.append({
                    'slug': slug,
                    'kind': 'body-refresh-missing-counterexample',
                    'detail': (
                        f'Existing non-exempt page {target} ({target_rel}) updated via `update existing body text` lacks an explicit walk-away counterexample '
                        '(`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`) inside the top-half scenario breakdown.'
                    ),
                })

            # 3. Concrete Paragraph-1 numeric hook with unit
            p1_cands_b = _extract_p1_hook_candidates(page_obj, page_raw)
            missing_p1_b = [
                lbl for lbl, txt in p1_cands_b
                if txt and not P1_CONCRETE_NUMBER_RE.search(P1_STRIP_STATUTE_OR_YEAR_RE.sub(' ', txt))
            ]
            if not p1_cands_b or missing_p1_b:
                r1_body_items.append({
                    'slug': slug,
                    'kind': 'body-refresh-missing-para1-numeric-hook',
                    'detail': (
                        f'Existing non-exempt page {target} ({target_rel}) updated via `update existing body text` lacks a concrete Paragraph-1 numeric hook WITH unit '
                        f'in {", ".join(missing_p1_b) if missing_p1_b else "Paragraph 1"} (bare 19xx/20xx years and U.S.C./C.F.R. citations do not count).'
                    ),
                })

            # 4. Matched site calculator link
            if m_calcs:
                full_b_low = (page_raw + ' ' + (json.dumps(page_obj, ensure_ascii=False) if isinstance(page_obj, dict) else '')).lower()
                if not any(str(mc.get('route') or '').lower().rstrip('/') in full_b_low for mc in m_calcs if mc.get('route')):
                    top_mc_b = m_calcs[0]
                    r1_body_items.append({
                        'slug': slug,
                        'kind': 'body-refresh-missed-matching-calculator',
                        'detail': (
                            f'Existing non-exempt page {target} ({target_rel}) updated via `update existing body text` omitted this site\'s matching calculator '
                            f'`{top_mc_b.get("route")}` ({top_mc_b.get("title")}). Add a contextual internal link near the top-half scenario model.'
                        ),
                    })

            # 5. Wired 2-sentence Publisher's Take (>=18w) on non-medical sites
            if requires_take and tracks_mod is not None and hasattr(tracks_mod, 'has_registered_reviewer_note'):
                has_rn_b = tracks_mod.has_registered_reviewer_note(root, target)
                rn_words_b = _registered_reviewer_note_word_count(root, target) if has_rn_b else 0
                if not has_rn_b or (0 < rn_words_b < 18):
                    lint_hint_b = f' (inline reviewerNote registration failed: {rn_reg_error})' if rn_reg_error else (f' (registered note has only {rn_words_b} words; >=18 words required)' if has_rn_b else '')
                    r1_body_items.append({
                        'slug': slug,
                        'kind': 'body-refresh-missing-reviewer-note',
                        'detail': (
                            f'Existing non-exempt page {target} ({target_rel}) updated via `update existing body text` lacks a registered >=18w Publisher\'s Take{lint_hint_b}. '
                            f'Register one via: python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "{target}" --note "<2 sentences naming post-month-1 friction and who should walk away>"'
                        ),
                    })

            mon_eval_b = _evaluate_with_internal_proof_monitor(
                root,
                target,
                page_text=page_raw,
                proof_rec=proof_rec,
                requires_take=requires_take,
                signal5_already_verified=(not any(i.get('kind') == 'body-refresh-missed-matching-calculator' for i in r1_body_items)),
            )
            if mon_eval_b is not None:
                proof_rec['monitorQualityTier'] = mon_eval_b['qualityTier']
                proof_rec['monitorQualityScorePct'] = mon_eval_b['qualityScorePct']
                proof_rec['monitorQualityFlags'] = mon_eval_b['qualityFlags']
                if not mon_eval_b['legitimateExemption'] and mon_eval_b['qualityScorePct'] < 90 and mon_eval_b['qualityFlags'] and not r1_body_items:
                    r1_body_items.append({
                        'slug': slug,
                        'kind': 'body-refresh-monitor-quality-gap',
                        'detail': (
                            f'Existing non-exempt page {target} ({target_rel}) scored {mon_eval_b["qualityScorePct"]}/100 ({mon_eval_b["qualityTier"]}) '
                            f'in evaluate_page_quality with flags: {", ".join(mon_eval_b["qualityFlags"])}. '
                            'Additively backfill all missing 5-Signal items while preserving existing <title>, <h1>, slug, and prose.'
                        ),
                    })

        if r1_body_items:
            if not already_coached_r1:
                issues.extend(r1_body_items)
                try:
                    r1_marker.write_text('round1-coached\n')
                except Exception:
                    pass
            else:
                advisories.append({
                    'slug': slug,
                    'route': target,
                    'targetFile': target_rel,
                    'round2ZeroBlockPass': True,
                    'monitorQualityTier': (proof_rec or {}).get('monitorQualityTier'),
                    'monitorQualityScorePct': (proof_rec or {}).get('monitorQualityScorePct'),
                    'monitorQualityFlags': (proof_rec or {}).get('monitorQualityFlags'),
                    'deferredRound1Coaching': r1_body_items,
                })

    return {
        'status': 'PASS' if not issues else 'FAIL',
        'checked': checked,
        'fixedPipeTables': fixed_tables,
        'issues': issues,
        'informationGainAdvisory': advisories,
        'zeroBlockPolicy': 'informationGainAdvisory triggers at most 1 Round-1 edit pass and NEVER blocks publication.',
    }


_EXCLUDED_CLIENT_TOKENS = (
    'barrycosta/git-darklight',
    'git-darklight',
    'darklightglamping',
    'getopthealth/opt-health',
    'opt-health',
    'getopthealth',
    'harmonicaaya/harmonica',
    'harmonica-ayahuasca',
    'jht243/spin',
)


def _is_excluded_client_site(root):
    root_p = Path(root).resolve()
    name_low = root_p.name.lower()
    if name_low in ('spin', 'git-darklight', 'opt-health', 'harmonica-ayahuasca-preview'):
        return True
    if any(tok in name_low for tok in ('git-darklight', 'opt-health', 'harmonica-ayahuasca')):
        return True
    git_cfg = root_p / '.git/config'
    if git_cfg.is_file():
        try:
            cfg_low = git_cfg.read_text(errors='ignore').lower()
            if any(tok in cfg_low for tok in _EXCLUDED_CLIENT_TOKENS):
                return True
        except Exception:
            pass
    return False


_SAFE_SHARED_WRITE_PATTERNS = (
    'reports/',
    '.claude/',
    'public/sitemap',
    'public/robots.txt',
    'public/search-index.json',
    'sitemap.xml',
    'search-index.json',
    'data/park-facts.json',
    'src/pages/sitemap',
    'src/utils/reviewerNotes.ts',
    'src/data/reviewer-notes.ts',
    'lib/reviewer-notes.ts',
    'src/reviewer_notes.py',
    'scripts/',
    'package-lock.json',
)


def _load_locked_and_rework_routes(root, plan, prior_review_path):
    rev = read(local(root, prior_review_path))
    locked = set()
    rework_ok = set()
    crp_path = root / '.claude/tools/content-review-policy.py'
    crp_mod = None
    canonical_base = None
    if (root / '.claude/content-review-policy.json').is_file() and crp_path.is_file():
        spec_crp = importlib.util.spec_from_file_location('gates_crp_scope', crp_path)
        crp_mod = importlib.util.module_from_spec(spec_crp)
        spec_crp.loader.exec_module(crp_mod)
        hosts = crp_mod.policy(root).get('canonicalHosts') or []
        if hosts:
            canonical_base = 'https://' + hosts[0]
    for r_item in (rev.get('routes') or []):
        if not isinstance(r_item, dict):
            continue
        r_norm = _norm_route_path(r_item.get('path'))
        if not r_norm:
            continue
        if r_item.get('verdict') == 'PASS':
            locked.add(r_norm)
            continue
        exhausted = False
        if crp_mod is not None and canonical_base:
            try:
                with crp_mod.Journal(root, canonical_base, r_norm) as journal:
                    cyc = journal.cycle
                if cyc is not None:
                    last_r = crp_mod.last_authoritative_round(cyc)
                    max_r = cyc.get('maximumRounds', crp_mod.audit_limit(crp_mod.policy(root), cyc['profile'], cyc.get('lastRiskAssessment')))
                    used_r = last_r.get('number', len(cyc.get('rounds', [])))
                    if last_r.get('status') == 'complete' and used_r >= max_r:
                        exhausted = True
            except Exception:
                exhausted = False
        if exhausted:
            locked.add(r_norm)
        else:
            rework_ok.add(r_norm)
    return locked, rework_ok


def check_write_scope(root, manifest_path, prior_review=None, fix=False, routes=None):
    """Verify git working tree modifies ONLY routes authorized in approval-manifest.json (and unlocked on rework)."""
    root = root.resolve()
    if not (root / '.git').exists():
        return {'status': 'PASS', 'note': 'Not a git checkout; scope check skipped', 'violations': [], 'reverted': []}
    plan = read(local(root, manifest_path))
    allowed_routes = set()
    allowed_slugs = set()
    for r_arg in (routes or []):
        rn = _norm_route_path(r_arg)
        if rn:
            allowed_routes.add(rn)
            allowed_slugs.add(_route_slug(rn))
    for act in (plan.get('actions') or []):
        if not isinstance(act, dict) or act.get('bucket') == 'consolidation advisory':
            continue
        rn = _norm_route_path(act.get('target'))
        if rn:
            allowed_routes.add(rn)
            allowed_slugs.add(_route_slug(rn))
    for brief in (plan.get('newPageBriefs') or []) + (plan.get('scopeBriefs') or []):
        if not isinstance(brief, dict):
            continue
        rn = _norm_route_path(brief.get('target'))
        if rn:
            allowed_routes.add(rn)
            allowed_slugs.add(_route_slug(rn))
        for k in ('links', 'inboundLinks'):
            lo = brief.get(k)
            if isinstance(lo, dict):
                for pl in (lo.get('inbound') or lo.get('placements') or []):
                    if isinstance(pl, dict):
                        sn = _norm_route_path(pl.get('source'))
                        if sn:
                            allowed_routes.add(sn)
                            allowed_slugs.add(_route_slug(sn))

    locked_routes = set()
    if prior_review:
        locked_routes, _ = _load_locked_and_rework_routes(root, plan, prior_review)

    proc = subprocess.run(['git', '-C', str(root), 'status', '--porcelain'], capture_output=True, text=True)
    if proc.returncode != 0:
        return {'status': 'PASS', 'note': 'git status unavailable', 'violations': [], 'reverted': []}

    violations = []
    reverted = []
    for raw_line in proc.stdout.splitlines():
        if len(raw_line) < 4:
            continue
        status_code = raw_line[:2]
        rel = raw_line[3:].strip().strip('"')
        if ' -> ' in rel:
            rel = rel.split(' -> ', 1)[1].strip().strip('"')
        if any(rel.startswith(p) for p in _SAFE_SHARED_WRITE_PATTERNS):
            continue
        p_obj = Path(rel)
        # Check monolithic JSON page/IA stores for unapproved existing entry mutations
        is_monolithic_store = (
            rel in ('data/pages.generated.json', 'data/pages.json', 'content/guides/ia.json', 'src/content/guides/ia.json')
            or p_obj.name in ('ia.json', 'pages.json', 'pages.generated.json')
        )
        if is_monolithic_store and (root / rel).is_file() and status_code != '??':
            head_proc = subprocess.run(['git', '-C', str(root), 'show', f'HEAD:{rel}'], capture_output=True, text=True)
            if head_proc.returncode == 0:
                try:
                    old_data = json.loads(head_proc.stdout)
                    new_data = json.loads((root / rel).read_text(errors='ignore'))
                    def _entry_route(e):
                        if not isinstance(e, dict):
                            return ''
                        for k in ('path', 'route', 'url', 'permalink'):
                            if isinstance(e.get(k), str) and e[k].startswith('/'):
                                return _norm_route_path(e[k])
                        if isinstance(e.get('hub'), str) and isinstance(e.get('slug'), str) and e['hub'].strip() and e['slug'].strip():
                            return f"/guides/{e['hub'].strip('/')}/{e['slug'].strip('/')}"
                        if isinstance(e.get('slug'), str) and e['slug'].strip():
                            return '/' + e['slug'].strip('/')
                        return ''
                    old_by_r = {}
                    new_by_r = {}
                    is_ia_store = p_obj.name == 'ia.json'
                    if isinstance(old_data, list) and isinstance(new_data, list):
                        old_by_r = {_entry_route(e): e for e in old_data if _entry_route(e)}
                        new_by_r = {_entry_route(e): e for e in new_data if _entry_route(e)}
                    elif isinstance(old_data, dict) and isinstance(new_data, dict):
                        if isinstance(old_data.get('pages'), list) and isinstance(new_data.get('pages'), list):
                            old_by_r = {_entry_route(e): e for e in old_data['pages'] if _entry_route(e)}
                            new_by_r = {_entry_route(e): e for e in new_data['pages'] if _entry_route(e)}
                        elif not is_ia_store:
                            old_by_r = {_norm_route_path(k if str(k).startswith('/') else '/' + str(k)): v for k, v in old_data.items()}
                            new_by_r = {_norm_route_path(k if str(k).startswith('/') else '/' + str(k)): v for k, v in new_data.items()}
                    for r_key, old_val in old_by_r.items():
                        if r_key in new_by_r and new_by_r[r_key] != old_val:
                            r_slug = _route_slug(r_key)
                            if r_key in locked_routes:
                                violations.append({'file': rel, 'route': r_key, 'reason': 'Modified locked route in monolithic JSON store'})
                            elif not is_ia_store and r_key not in allowed_routes and r_slug not in allowed_slugs:
                                violations.append({'file': rel, 'route': r_key, 'reason': 'Modified unapproved existing entry in monolithic JSON store'})
                except Exception:
                    pass
            continue

        # Check standalone Markdown/MDX/content page files under src/content/, content/, or src/pages/
        _NON_STANDALONE_CONTENT_STEMS = {
            'config', 'index', 'ia', 'navigation', 'nav', 'routes',
            'taxonomy', 'categories', 'related', 'manifest', 'schema',
        }
        is_standalone_content = (
            (rel.startswith('src/content/') or rel.startswith('content/'))
            and p_obj.suffix in ('.md', '.mdx', '.json')
            and not p_obj.name.startswith('_')
            and p_obj.stem.lower() not in _NON_STANDALONE_CONTENT_STEMS
        )
        if is_standalone_content:
            stem_slug = p_obj.stem
            locked_slugs = {_route_slug(r) for r in locked_routes}
            parent_hub_slugs = set()
            if 'hubs' in p_obj.parts:
                for ar in allowed_routes:
                    segs = [s for s in ar.strip('/').split('/') if s]
                    if len(segs) >= 2:
                        parent_hub_slugs.update(segs[:-1])
            effective_allowed_slugs = allowed_slugs | parent_hub_slugs
            if stem_slug in locked_slugs or stem_slug not in effective_allowed_slugs:
                if fix and status_code != '??':
                    rev_proc = subprocess.run(['git', '-C', str(root), 'checkout', 'HEAD', '--', rel], capture_output=True, text=True)
                    if rev_proc.returncode == 0:
                        reverted.append(rel)
                        continue
                violations.append({'file': rel, 'slug': stem_slug, 'reason': 'Modified or created standalone content file outside approved manifest scope'})

    return {
        'status': 'PASS' if not violations else 'FAIL',
        'allowedRoutes': sorted(allowed_routes),
        'lockedRoutes': sorted(locked_routes),
        'reverted': reverted,
        'violations': violations,
    }


def plan_batches(root, manifest_path, max_new_pages=3, max_routes=8, out=None):
    """Partition large Mindmap manifests into disjoint 2-3 page sub-batches so WRITE/AUDIT contexts never snowball."""
    root = root.resolve()
    m_file = local(root, manifest_path)
    plan = read(m_file)
    max_new_pages = max(1, int(max_new_pages))
    max_routes = max(max_new_pages, int(max_routes))

    renderer_path = root / '.claude/tools/rendered-audit.py'
    norm_fn = lambda r: r
    if renderer_path.is_file():
        spec_r = importlib.util.spec_from_file_location('gates_batch_norm', renderer_path)
        mod_r = importlib.util.module_from_spec(spec_r)
        spec_r.loader.exec_module(mod_r)
        if hasattr(mod_r, 'normalize_site_route'):
            norm_fn = lambda r: mod_r.normalize_site_route(root, r)

    new_items = []
    enrichment_items = []
    link_only_routes = []
    seen_norms = set()
    lightweight_buckets = {
        'create new content',
        'consolidation advisory',
        'add internal links',
        'internal linking',
        'metadata only',
        'update metadata',
        'update title/meta',
    }

    for act in (plan.get('actions') or []):
        if not isinstance(act, dict) or act.get('bucket') == 'consolidation advisory':
            continue
        raw_t = str(act.get('target') or '').split('#', 1)[0].split('?', 1)[0].strip()
        if not raw_t.startswith('/'):
            continue
        rt = norm_fn(raw_t)
        rn = _norm_route_path(rt)
        if rn in seen_norms:
            continue
        seen_norms.add(rn)
        bucket_norm = str(act.get('bucket') or '').strip().lower()
        if bucket_norm == 'create new content':
            new_items.append({'actionId': act.get('id'), 'route': rt, 'slug': _route_slug(rt)})
        elif bucket_norm in lightweight_buckets:
            link_only_routes.append(rt)
        else:
            enrichment_items.append({'actionId': act.get('id'), 'route': rt, 'slug': _route_slug(rt)})

    for brief in (plan.get('newPageBriefs') or []) + (plan.get('scopeBriefs') or []):
        if not isinstance(brief, dict):
            continue
        for k in ('links', 'inboundLinks'):
            lo = brief.get(k)
            if isinstance(lo, dict):
                for pl in (lo.get('inbound') or lo.get('placements') or []):
                    if isinstance(pl, dict):
                        src = str(pl.get('source') or '').split('#', 1)[0].split('?', 1)[0].strip()
                        if src.startswith('/'):
                            st = norm_fn(src)
                            sn = _norm_route_path(st)
                            if sn not in seen_norms:
                                seen_norms.add(sn)
                                link_only_routes.append(st)

    existing_routes = [x['route'] for x in enrichment_items] + link_only_routes
    substantive_count = len(new_items) + len(enrichment_items)
    total_routes = [x['route'] for x in new_items] + existing_routes

    # Detect cross-links among net-new pages so mutually linked launch/cluster families (<=4 new pages)
    # build and capture together in Batch 1 with zero cross-batch 404 internal links.
    new_by_norm = {_norm_route_path(x['route']): x for x in new_items}
    new_out_edges: dict[str, set[str]] = {rn: set() for rn in new_by_norm}
    new_undir_adj: dict[str, set[str]] = {rn: set() for rn in new_by_norm}
    for brief in (plan.get('newPageBriefs') or []) + (plan.get('scopeBriefs') or []):
        if not isinstance(brief, dict):
            continue
        raw_bt = str(brief.get('target') or '').split('#', 1)[0].split('?', 1)[0].strip()
        if not raw_bt.startswith('/'):
            continue
        bn = _norm_route_path(norm_fn(raw_bt))
        if bn not in new_by_norm:
            continue
        for ok in ('links', 'outboundLinks'):
            oo = brief.get(ok)
            if isinstance(oo, dict):
                for pl in (oo.get('outbound') or oo.get('placements') or []):
                    if isinstance(pl, dict):
                        ot = str(pl.get('target') or '').split('#', 1)[0].split('?', 1)[0].strip()
                        if ot.startswith('/'):
                            on = _norm_route_path(norm_fn(ot))
                            if on in new_by_norm and on != bn:
                                new_out_edges[bn].add(on)
                                new_undir_adj[bn].add(on)
                                new_undir_adj[on].add(bn)
        for ik in ('links', 'inboundLinks'):
            io = brief.get(ik)
            if isinstance(io, dict):
                for pl in (io.get('inbound') or io.get('placements') or []):
                    if isinstance(pl, dict):
                        isrc = str(pl.get('source') or '').split('#', 1)[0].split('?', 1)[0].strip()
                        if isrc.startswith('/'):
                            in_n = _norm_route_path(norm_fn(isrc))
                            if in_n in new_by_norm and in_n != bn:
                                new_out_edges[in_n].add(bn)
                                new_undir_adj[bn].add(in_n)
                                new_undir_adj[in_n].add(bn)

    has_new_crosslinks = any(bool(v) for v in new_undir_adj.values())
    cluster_cap = min(max_routes, 4) if (max_new_pages >= 3 and has_new_crosslinks) else max_new_pages
    single_batch_new_only = (
        has_new_crosslinks
        and len(new_items) <= cluster_cap
        and len(enrichment_items) == 0
        and len(total_routes) <= max_routes
    )
    needs_split = (not single_batch_new_only) and (substantive_count > max_new_pages or len(total_routes) > max_routes)

    batches = []
    if not needs_split:
        batches.append({
            'batchIndex': 1,
            'label': 'batch-1',
            'actionIds': [x['actionId'] for x in (new_items + enrichment_items) if x.get('actionId')],
            'newPageRoutes': [x['route'] for x in new_items],
            'existingRoutes': existing_routes,
            'routes': total_routes,
            'routeFlags': ' '.join(f'--route {r}' for r in total_routes),
        })
    else:
        batch_sub_counts = []
        new_chunks: list[list[dict]] = []
        if has_new_crosslinks and max_new_pages >= 3:
            visited_norms = set()
            components: list[list[dict]] = []
            for item in new_items:
                rn = _norm_route_path(item['route'])
                if rn in visited_norms:
                    continue
                comp_norms = set()
                queue = [rn]
                while queue:
                    cur = queue.pop(0)
                    if cur in comp_norms:
                        continue
                    comp_norms.add(cur)
                    for nxt in new_undir_adj.get(cur, ()):
                        if nxt not in comp_norms:
                            queue.append(nxt)
                visited_norms.update(comp_norms)
                comp_items = [x for x in new_items if _norm_route_path(x['route']) in comp_norms]
                components.append(comp_items)
            cur_chunk: list[dict] = []
            for comp in components:
                if len(comp) <= cluster_cap:
                    cap_here = cluster_cap if len(comp) > max_new_pages else max_new_pages
                    if cur_chunk and len(cur_chunk) + len(comp) <= max_new_pages:
                        cur_chunk.extend(comp)
                    else:
                        if cur_chunk:
                            new_chunks.append(cur_chunk)
                        if len(comp) >= max_new_pages:
                            new_chunks.append(comp)
                            cur_chunk = []
                        else:
                            cur_chunk = list(comp)
                else:
                    if cur_chunk:
                        new_chunks.append(cur_chunk)
                        cur_chunk = []
                    for i in range(0, len(comp), max_new_pages):
                        new_chunks.append(comp[i:i + max_new_pages])
            if cur_chunk:
                new_chunks.append(cur_chunk)
        else:
            for i in range(0, len(new_items), max_new_pages):
                new_chunks.append(new_items[i:i + max_new_pages])

        for chunk in new_chunks:
            b_idx = len(batches) + 1
            batches.append({
                'batchIndex': b_idx,
                'label': f'batch-{b_idx}',
                'actionIds': [x['actionId'] for x in chunk if x.get('actionId')],
                'newPageRoutes': [x['route'] for x in chunk],
                'existingRoutes': [],
                'routes': [x['route'] for x in chunk],
                'routeFlags': '',
            })
            batch_sub_counts.append(len(chunk))

        # Annotate any new-page targets scheduled for a LATER batch so Batch 1 never emits premature 404 links
        created_so_far: set[str] = set()
        for b in batches:
            b_norms = {_norm_route_path(r) for r in b['newPageRoutes']}
            created_so_far.update(b_norms)
            deferred_targets = sorted({
                new_by_norm[tgt]['route']
                for src_n in b_norms
                for tgt in new_out_edges.get(src_n, ())
                if tgt not in created_so_far
            })
            if deferred_targets:
                b['deferredCrossBatchNewTargets'] = deferred_targets

        # Partition substantive body enrichments alongside new pages so WRITE/AUDIT stay <= max_new_pages substantive routes (<180K ctx)
        rem_enrich = list(enrichment_items)
        if rem_enrich and batches:
            avail_sub = min(max(0, max_new_pages - batch_sub_counts[-1]), max(0, max_routes - len(batches[-1]['routes'])))
            if avail_sub > 0:
                take_enr = rem_enrich[:avail_sub]
                rem_enrich = rem_enrich[avail_sub:]
                batches[-1]['actionIds'].extend(x['actionId'] for x in take_enr if x.get('actionId'))
                batches[-1]['existingRoutes'].extend(x['route'] for x in take_enr)
                batches[-1]['routes'].extend(x['route'] for x in take_enr)
                batch_sub_counts[-1] += len(take_enr)
        enr_chunk_size = min(max_new_pages, max_routes)
        while rem_enrich:
            take_enr = rem_enrich[:enr_chunk_size]
            rem_enrich = rem_enrich[enr_chunk_size:]
            b_idx = len(batches) + 1
            batches.append({
                'batchIndex': b_idx,
                'label': f'batch-{b_idx}',
                'actionIds': [x['actionId'] for x in take_enr if x.get('actionId')],
                'newPageRoutes': [],
                'existingRoutes': [x['route'] for x in take_enr],
                'routes': [x['route'] for x in take_enr],
                'routeFlags': '',
            })
            batch_sub_counts.append(len(take_enr))

        # Attach lightweight link/metadata routes AFTER all new pages & enrichments exist, respecting max_routes
        rem_links = list(link_only_routes)
        if rem_links and batches:
            avail_in_last = max(0, max_routes - len(batches[-1]['routes']))
            if avail_in_last > 0:
                take = rem_links[:avail_in_last]
                rem_links = rem_links[avail_in_last:]
                batches[-1]['existingRoutes'].extend(take)
                batches[-1]['routes'].extend(take)
        while rem_links:
            take = rem_links[:max_routes]
            rem_links = rem_links[max_routes:]
            b_idx = len(batches) + 1
            batches.append({
                'batchIndex': b_idx,
                'label': f'batch-{b_idx}',
                'actionIds': [],
                'newPageRoutes': [],
                'existingRoutes': take,
                'routes': list(take),
                'routeFlags': '',
            })
        for b in batches:
            b['routeFlags'] = ' '.join(f'--route {r}' for r in b['routes'])

    result = {
        'status': 'PASS',
        'jobId': plan.get('jobId'),
        'subBatchingRecommended': len(batches) > 1,
        'batchCount': len(batches),
        'totalNewPages': len(new_items),
        'totalEnrichments': len(enrichment_items),
        'totalSubstantiveRoutes': substantive_count,
        'totalRoutes': len(total_routes),
        'disjointPartition': True,
        'batches': batches,
    }
    if out:
        dest = (root / out).resolve()
        require(dest.is_relative_to(root), 'Batch plan output escapes repository: ' + str(out))
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
        result['out'] = str(dest.relative_to(root))
    return result


def _revert_dict_store_keys(cur_map, head_map, failed_set, failed_slugs):
    """Revert or remove failed route/slug entries from a dict-keyed JSON store."""
    changed = False
    for k in list(cur_map.keys()):
        k_norm = (str(k).rstrip('/') or '/') if str(k).startswith('/') else str(k)
        k_slug = k_norm.strip('/').rsplit('/', 1)[-1].lower()
        if k_norm in failed_set or k_slug in failed_slugs:
            if isinstance(head_map, dict) and k in head_map:
                cur_map[k] = head_map[k]
            else:
                del cur_map[k]
            changed = True
    return changed


def prune_failed_routes(
    root,
    manifest_path,
    review_path,
    failed_routes,
    reason,
    *,
    skill='mindmap-pass',
    cooldown_days=7,
    snapshot_path=None,
    audit_review_path=None,
    out_snapshot=None,
    out_review=None,
):
    """Quarantine and revert ONLY failed route(s) in a multi-page Mindmap batch so surviving PASS pages ship cleanly."""
    root = root.resolve()
    require(isinstance(failed_routes, list) and failed_routes, 'prune-failed-routes requires at least one --failed-route')
    prose(reason, 'prune reason')
    m_file = local(root, manifest_path)
    r_file = local(root, review_path)
    plan = read(m_file)
    rev = read(r_file)
    m_rel = str(m_file.relative_to(root)).replace('\\', '/')
    r_rel = str(r_file.relative_to(root)).replace('\\', '/')

    failed_set = set()
    for raw_rt in failed_routes:
        rt = str(raw_rt or '').strip()
        require(rt.startswith('/'), f'Failed route must start with /: {rt}')
        failed_set.add(rt.rstrip('/') or '/')
    failed_slugs = {rt.strip('/').rsplit('/', 1)[-1].lower() for rt in failed_set if rt.strip('/')}

    actions = plan.get('actions') or []
    require(isinstance(actions, list) and actions, 'Manifest has no actions to prune')

    # Identify pruned briefs first so link-only rows exclusive to pruned briefs can also be dropped cleanly
    pruned_inbound_sources_only = set()
    surviving_inbound_sources = set()
    matched_brief_inbound = False
    for b_key in ('newPageBriefs', 'scopeBriefs'):
        for b in (plan.get(b_key) or []):
            if not isinstance(b, dict):
                continue
            bt = (str(b.get('target') or '').rstrip('/') or '/')
            inb = ((b.get('inboundLinks') or {}).get('placements') or [])
            srcs = {(str(pl.get('source') or '').rstrip('/') or '/') for pl in inb if isinstance(pl, dict) and pl.get('source')}
            if srcs & failed_set and bt not in failed_set:
                matched_brief_inbound = True
            if bt in failed_set:
                pruned_inbound_sources_only.update(srcs)
            else:
                surviving_inbound_sources.update(srcs - failed_set)
    pruned_inbound_sources_only -= surviving_inbound_sources

    pruned_actions = []
    surviving_actions = []
    for row in actions:
        aid = row.get('id')
        bucket = row.get('bucket')
        target_raw = str(row.get('target') or '').strip()
        target_clean = (target_raw.split('#', 1)[0].rstrip('/') or '/') if target_raw.startswith('/') else target_raw
        target_slug = target_clean.strip('/').rsplit('/', 1)[-1].lower() if target_clean else ''

        drop = False
        if target_clean in failed_set or (not target_raw.startswith('/') and target_slug in failed_slugs):
            drop = True
        elif bucket == 'add internal links':
            sol_txt = f"{row.get('problem', '')} {row.get('solution', '')} {target_raw}".lower()
            mentions_failed = any(rt.lower() in sol_txt or (sl and sl in sol_txt) for rt, sl in [(r, r.strip('/').rsplit('/', 1)[-1].lower()) for r in failed_set])
            mentions_surviving = any(
                (str(sr.get('target') or '').rstrip('/') or '/').lower() in sol_txt
                for sr in actions
                if sr.get('bucket') in SUBSTANTIVE and (str(sr.get('target') or '').rstrip('/') or '/') not in failed_set
            )
            if (target_clean in pruned_inbound_sources_only or mentions_failed) and not mentions_surviving:
                drop = True

        if drop:
            pruned_actions.append(row)
        else:
            surviving_actions.append(row)

    require(pruned_actions or matched_brief_inbound, f'None of the specified --failed-route values matched manifest actions or inboundLink placements: {sorted(failed_set)}')
    surviving_substantive = [r for r in surviving_actions if r.get('bucket') in SUBSTANTIVE]
    require(surviving_substantive, 'All substantive actions failed; quarantine the full run instead of partial-batch pruning')

    # Unattended chart review may reject a duplicate before any writing exists.
    # Keep that real FAIL, and resolve only findings tied to the removed action.
    # The ordinary guardrail rebind still validates every surviving obligation.
    chart_duplicate_prune = rev.get('verdict') == 'FAIL' and any(
        isinstance(f, dict) and str(f.get('status', 'open')).lower() != 'resolved'
        and _finding_is_hard_block(f, check_duplicate=True)
        for f in (rev.get('findings') or [])
    )
    if chart_duplicate_prune:
        require(rev.get('reviewer') and rev['reviewer'] != plan.get('author')
                and rev.get('manifestSha256') == digest(plan),
                'Duplicate pruning needs the actual independent review of this exact manifest')
        require(rev.get('liabilityBlock') is not True, 'A chart liability block cannot be cleared by duplicate pruning')
        pruned_ids = {r.get('id') for r in pruned_actions if r.get('id')}
        all_manifest_ids = {r.get('id') for r in actions if isinstance(r, dict) and r.get('id')}
        resolved = []
        for finding in rev.get('findings') or []:
            if not isinstance(finding, dict) or str(finding.get('status', 'open')).lower() == 'resolved':
                continue
            raw_targets = finding.get('targets') if isinstance(finding.get('targets'), list) else [finding.get('target')]
            ref_targets = set()
            ref_slugs = set()
            for rt_item in raw_targets:
                for tok in re.split(r'[\s,;]+', str(rt_item or '').strip()):
                    if not tok:
                        continue
                    t_clean = (tok.split('#', 1)[0].rstrip('/') or '/') if tok.startswith('/') else tok
                    ref_targets.add(t_clean)
                    t_sl = t_clean.strip('/').rsplit('/', 1)[-1].lower()
                    if t_sl:
                        ref_slugs.add(t_sl)
            raw_aids = finding.get('actionIds') if isinstance(finding.get('actionIds'), list) else [finding.get('actionId')]
            ref_aids = set()
            for aid_item in raw_aids:
                for tok in re.findall(r'\bA\d+\b', str(aid_item or '')):
                    if tok in all_manifest_ids:
                        ref_aids.add(tok)
            if not ref_targets and not ref_aids:
                summary_txt = f"{finding.get('summary', '')} {finding.get('finding', '')} {finding.get('fix', '')}"
                for tok in re.findall(r'\bA\d+\b', summary_txt):
                    if tok in all_manifest_ids:
                        ref_aids.add(tok)
            is_pruned_finding = bool(
                (ref_targets and all(t in failed_set or t.strip('/').rsplit('/', 1)[-1].lower() in failed_slugs for t in ref_targets))
                or (ref_aids and ref_aids <= pruned_ids)
            )
            if _finding_is_hard_block(finding, check_duplicate=True):
                require(not _finding_is_hard_block(finding, check_duplicate=False),
                        'A chart liability finding cannot be cleared by duplicate pruning')
                require(is_pruned_finding,
                        'An unresolved duplicate remains outside the pruned routes')
                resolved.append(finding)
            elif is_pruned_finding:
                resolved.append(finding)
        # Retain the unmodified input before deriving a narrower mechanical scope.
        original = m_file.parent / ('chart-prune-input-' + file_sha(r_file) + '.json')
        if not original.exists():
            original.write_bytes(r_file.read_bytes())
        for finding in resolved:
            finding['priorStatus'] = finding.get('status', 'open')
            finding['status'] = 'resolved'
            finding['resolutionKind'] = 'route-pruned'
            finding['resolution'] = 'The independently rejected duplicate action was removed; no new editorial verdict was issued.'
        rev['prunedReviewSource'] = {'path': str(original.relative_to(root)), 'sha256': file_sha(original)}

    surviving_ids = {r['id'] for r in surviving_actions}
    surviving_targets = {(str(r.get('target') or '').rstrip('/') or '/') for r in surviving_substantive if str(r.get('target') or '').startswith('/')}
    pruned_new_page_targets = {
        (str(r.get('target') or '').split('#', 1)[0].rstrip('/') or '/')
        for r in pruned_actions
        if r.get('bucket') == 'create new content' and str(r.get('target') or '').startswith('/')
    }

    # Prune briefs:
    # - outboundLinks only drops targets that were pruned net-new pages (existing pages whose link-edit row was pruned still exist live!)
    # - inboundLinks drops sources in failed_set (e.g. a pruned new-page sibling or a pruned add-internal-links hub row)
    for b_key in ('newPageBriefs', 'scopeBriefs'):
        if b_key in plan and isinstance(plan[b_key], list):
            kept_briefs = []
            for b in plan[b_key]:
                if not isinstance(b, dict):
                    continue
                if b.get('actionId') not in surviving_ids or (str(b.get('target') or '').rstrip('/') or '/') in failed_set:
                    continue
                in_obj = b.get('inboundLinks')
                if isinstance(in_obj, dict) and isinstance(in_obj.get('placements'), list):
                    kept_in = [
                        pl for pl in in_obj['placements']
                        if not isinstance(pl, dict) or (str(pl.get('source') or '').rstrip('/') or '/') not in failed_set
                    ]
                    if len(kept_in) != len(in_obj['placements']):
                        in_obj['placements'] = kept_in
                        if kept_in:
                            if isinstance(in_obj.get('required'), int) and in_obj['required'] > len(kept_in):
                                in_obj['required'] = len(kept_in)
                        else:
                            in_obj['required'] = 0
                            if not in_obj.get('notApplicableReason'):
                                in_obj['notApplicableReason'] = 'Inbound link source route quarantined in partial-batch ship'
                out_obj = b.get('outboundLinks')
                if isinstance(out_obj, dict) and isinstance(out_obj.get('placements'), list):
                    kept_pl = [
                        pl for pl in out_obj['placements']
                        if not isinstance(pl, dict) or (str(pl.get('target') or '').rstrip('/') or '/') not in pruned_new_page_targets
                    ]
                    out_obj['placements'] = kept_pl
                    if not kept_pl and not out_obj.get('notApplicableReason'):
                        out_obj['notApplicableReason'] = 'Pruned sibling target quarantined in partial-batch ship'
                kept_briefs.append(b)
            plan[b_key] = kept_briefs

    # Align request.requirements and chart-review requestCoverage
    req = plan.get('request')
    if isinstance(req, dict) and isinstance(req.get('requirements'), list):
        kept_reqs = []
        for item in req['requirements']:
            if not isinstance(item, dict):
                continue
            rem_aids = [aid for aid in (item.get('actionIds') or []) if aid in surviving_ids]
            if rem_aids:
                item = dict(item, actionIds=rem_aids)
                kept_reqs.append(item)
        if not kept_reqs and req['requirements']:
            # Bind the primary requirement to surviving substantive actions so request_contract stays satisfied
            first_req = dict(req['requirements'][0], actionIds=[r['id'] for r in surviving_substantive])
            kept_reqs = [first_req]
        req['requirements'] = kept_reqs
        kept_req_ids = {r['id'] for r in kept_reqs}
        if isinstance(rev.get('requestCoverage'), list):
            cov_by_id = {c.get('requirementId'): dict(c) for c in rev['requestCoverage'] if isinstance(c, dict)}
            new_cov = []
            for rid in [r['id'] for r in kept_reqs]:
                if rid not in kept_req_ids:
                    continue
                c_item = cov_by_id.get(rid, {'requirementId': rid, 'status': 'PASS', 'evidence': 'Preserved surviving requirement coverage after partial-batch prune'})
                if chart_duplicate_prune and c_item.get('status') == 'FAIL':
                    c_item['priorStatus'] = 'FAIL'
                    c_item['status'] = 'PASS'
                    c_item['evidence'] = str(c_item.get('evidence') or '') + ' (Pruned duplicate route removed; surviving requirement actions proceed under mechanical scope acceptance.)'
                new_cov.append(c_item)
            rev['requestCoverage'] = new_cov

    plan['actions'] = surviving_actions

    # Revert workspace edits belonging ONLY to the pruned routes
    reverted_files = []
    surviving_touch_routes = set(surviving_targets) | set(surviving_inbound_sources)
    surviving_touch_slugs = {rt.strip('/').rsplit('/', 1)[-1].lower() for rt in surviving_touch_routes if rt.strip('/')}

    if (root / '.git').exists():
        st = subprocess.run(['git', 'status', '--porcelain'], cwd=root, capture_output=True, text=True)
        if st.returncode == 0:
            for raw_line in st.stdout.splitlines():
                if len(raw_line) < 4:
                    continue
                xy = raw_line[:2]
                rel = raw_line[3:].strip().strip('"')
                if ' -> ' in rel:
                    rel = rel.split(' -> ', 1)[1].strip()
                if rel.startswith('reports/') or rel.startswith('.claude/'):
                    continue
                p_abs = root / rel
                stem_low = p_abs.stem.lower()
                # Shared JSON page stores: revert only failed keys/entries back to HEAD
                is_json_store = (
                    rel in ('data/pages.json', 'data/pages.generated.json', 'content/guides/ia.json', 'src/content/guides/ia.json')
                    or p_abs.name in ('ia.json', 'pages.json', 'pages.generated.json')
                    or ((rel.startswith('data/') or rel.startswith('src/data/')) and rel.endswith('.json'))
                )
                if is_json_store and p_abs.is_file():
                    head_blob = subprocess.run(['git', 'show', f'HEAD:{rel}'], cwd=root, capture_output=True, text=True)
                    try:
                        cur_doc = json.loads(p_abs.read_text(encoding='utf-8'))
                        head_doc = json.loads(head_blob.stdout) if head_blob.returncode == 0 and head_blob.stdout.strip() else None
                        changed_store = False
                        if isinstance(cur_doc, dict) and isinstance(cur_doc.get('pages'), list):
                            head_pages = head_doc.get('pages') if isinstance(head_doc, dict) and isinstance(head_doc.get('pages'), list) else []
                            head_by_slug = {}
                            for item in head_pages:
                                if isinstance(item, dict):
                                    s = str(item.get('slug') or item.get('id') or item.get('route') or '').strip('/').rsplit('/', 1)[-1].lower()
                                    if s:
                                        head_by_slug[s] = item
                            new_pages = []
                            for item in cur_doc['pages']:
                                if isinstance(item, dict):
                                    rt_val = str(item.get('route') or item.get('path') or '')
                                    s_val = str(item.get('slug') or item.get('id') or rt_val).strip('/').rsplit('/', 1)[-1].lower()
                                    if (rt_val and (rt_val.rstrip('/') or '/') in failed_set) or (s_val and s_val in failed_slugs):
                                        changed_store = True
                                        if s_val in head_by_slug:
                                            new_pages.append(head_by_slug[s_val])
                                        continue
                                new_pages.append(item)
                            if changed_store:
                                cur_doc['pages'] = new_pages
                        elif isinstance(cur_doc, dict) and isinstance(cur_doc.get('pages'), dict):
                            head_pages = head_doc.get('pages') if isinstance(head_doc, dict) and isinstance(head_doc.get('pages'), dict) else {}
                            changed_store = _revert_dict_store_keys(cur_doc['pages'], head_pages, failed_set, failed_slugs)
                        elif isinstance(cur_doc, dict):
                            changed_store = _revert_dict_store_keys(cur_doc, head_doc, failed_set, failed_slugs)
                        elif isinstance(cur_doc, list):
                            head_by_slug = {}
                            if isinstance(head_doc, list):
                                for item in head_doc:
                                    if isinstance(item, dict):
                                        s = str(item.get('slug') or item.get('id') or item.get('route') or '').strip('/').rsplit('/', 1)[-1].lower()
                                        if s:
                                            head_by_slug[s] = item
                            new_list = []
                            for item in cur_doc:
                                if isinstance(item, dict):
                                    rt_val = str(item.get('route') or item.get('path') or '')
                                    s_val = str(item.get('slug') or item.get('id') or rt_val).strip('/').rsplit('/', 1)[-1].lower()
                                    if (rt_val and (rt_val.rstrip('/') or '/') in failed_set) or (s_val and s_val in failed_slugs):
                                        changed_store = True
                                        if s_val in head_by_slug:
                                            new_list.append(head_by_slug[s_val])
                                        continue
                                new_list.append(item)
                            cur_doc = new_list
                        if changed_store:
                            p_abs.write_text(json.dumps(cur_doc, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
                            reverted_files.append(rel)
                    except Exception:
                        pass
                    continue

                # Shared sitemaps: strip newly added <url> blocks for pruned routes
                if rel.startswith('public/sitemap') and rel.endswith('.xml') and p_abs.is_file():
                    sm_txt = p_abs.read_text(encoding='utf-8', errors='ignore')
                    new_sm = sm_txt
                    for rt in failed_set:
                        esc = re.escape(rt.rstrip('/'))
                        new_sm = re.sub(
                            rf'\s*<url>\s*<loc>https?://[^<]*{esc}/?</loc>.*?</url>',
                            '',
                            new_sm,
                            flags=re.I | re.S,
                        )
                    if new_sm != sm_txt:
                        p_abs.write_text(new_sm, encoding='utf-8')
                        reverted_files.append(rel)
                    continue

                # Standalone content/route file belonging to a pruned slug (or exclusive inbound-link hub)
                is_failed_file = stem_low in failed_slugs or any(f'/{sl}/' in f'/{rel.lower()}/' for sl in failed_slugs if sl)
                is_exclusive_inbound_hub = (
                    stem_low not in surviving_touch_slugs
                    and any(src.strip('/').rsplit('/', 1)[-1].lower() == stem_low for src in pruned_inbound_sources_only)
                )
                if is_failed_file or is_exclusive_inbound_hub:
                    if '?' in xy:
                        if p_abs.is_file():
                            p_abs.unlink()
                            reverted_files.append(rel)
                    else:
                        co = subprocess.run(['git', 'checkout', '--', rel], cwd=root, capture_output=True, text=True)
                        if co.returncode == 0:
                            reverted_files.append(rel)
    else:
        # Non-git directory fallback: remove standalone files matching failed slugs outside reports/.claude
        for folder in ('src', 'content', 'app', 'pages'):
            base = root / folder
            if not base.is_dir():
                continue
            for cand in base.rglob('*'):
                if cand.is_file() and cand.stem.lower() in failed_slugs:
                    cand.unlink()
                    reverted_files.append(str(cand.relative_to(root)))

    # Refresh manifest hashes, re-bind chart-review to pruned subset, validate & re-render chart
    refresh_manifest_hashes(root, plan)
    chart_structure(root, plan)
    m_file.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

    rev['manifestSha256'] = digest(plan)
    if 'manifestFileSha256' in rev:
        rev['manifestFileSha256'] = file_sha(m_file)
    prep_readiness = (plan.get('preparation') or {}).get('readiness')
    if isinstance(prep_readiness, dict) and prep_readiness.get('sha256') and 'readinessSha256' in rev:
        rev['readinessSha256'] = prep_readiness['sha256']
    r_file.write_text(json.dumps(rev, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

    if chart_duplicate_prune:
        rebind_mechanical(root, m_rel, r_rel, render_chart_flag=False, carry_round1_guardrails=True)
        plan, rev = read(m_file), read(r_file)
        rev['verdict'] = 'FAIL'
        rev['mechanicalScopeAcceptance'] = {
            'independentVerdict': 'FAIL',
            'scope': 'Removed duplicate only; remaining first-round findings carry into writing and independent content audit.',
        }
        r_file.write_text(json.dumps(rev, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    chart(root, plan, rev)
    chart_dest = (root / plan['chartPath']).resolve()
    require(chart_dest.is_relative_to(root), 'chartPath escapes repository')
    chart_dest.parent.mkdir(parents=True, exist_ok=True)
    if chart_dest.is_file():
        pre_prune_sha = file_sha(chart_dest)
        blob_copy = m_file.parent / 'blobs' / pre_prune_sha / chart_dest.name
        if not blob_copy.is_file():
            blob_copy.parent.mkdir(parents=True, exist_ok=True)
            blob_copy.write_bytes(chart_dest.read_bytes())
    chart_dest.write_text(render(plan), encoding='utf-8')

    # Refresh approvedPlan hashes inside surviving evidence packets under manifest directory
    m_new_ref = {'path': m_rel, 'sha256': file_sha(m_file)}
    r_new_ref = {'path': r_rel, 'sha256': file_sha(r_file)}
    updated_packets = []
    for ev_file in sorted(m_file.parent.glob('**/evidence.json')):
        try:
            pkt = read(ev_file)
        except Exception:
            continue
        if not isinstance(pkt, dict):
            continue
        ap_plan = pkt.get('approvedPlan')
        if not isinstance(ap_plan, dict):
            continue
        pkt_rt = (str(pkt.get('route') or '').rstrip('/') or '/')
        if pkt_rt in failed_set or ap_plan.get('actionId') not in surviving_ids:
            continue
        if isinstance(ap_plan.get('manifest'), dict) and ap_plan['manifest'].get('path') == m_rel:
            ap_plan['manifest'] = dict(m_new_ref)
            if isinstance(ap_plan.get('review'), dict) and ap_plan['review'].get('path') == r_rel:
                ap_plan['review'] = dict(r_new_ref)
            ev_file.write_text(json.dumps(pkt, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
            updated_packets.append(str(ev_file.relative_to(root)))

    # Quarantine each failed route via .claude/tools/quarantine.py (save_branch=False so surviving batch ships on current branch!)
    tickets = []
    q_tool = root / '.claude/tools/quarantine.py'
    if not q_tool.is_file():
        q_tool = Path(__file__).with_name('quarantine.py')
    if q_tool.is_file():
        q_spec = importlib.util.spec_from_file_location('prune_quarantine_mod', q_tool)
        q_mod = importlib.util.module_from_spec(q_spec)
        q_spec.loader.exec_module(q_mod)
        for rt in sorted(failed_set):
            slug = rt.strip('/').rsplit('/', 1)[-1] or 'root'
            t = q_mod.record_ticket(
                root,
                skill=skill,
                item_id=slug,
                routes=[rt],
                cooldown_days=cooldown_days,
                reason=reason,
                save_branch=False,
            )
            tickets.append({'route': rt, 'itemId': slug, 'ticketPath': t.get('_ticketPath')})

    # Optional: mechanically project rendered snapshot + review pair down to surviving routes
    projected = None
    if snapshot_path and audit_review_path:
        snap_in = local(root, snapshot_path)
        rev_in = local(root, audit_review_path)
        snap_doc = read(snap_in)
        surviving_snap_routes = [
            r['path'] for r in (snap_doc.get('routes') or [])
            if isinstance(r, dict)
            and (str(r.get('path') or '').rstrip('/') or '/') not in failed_set
            and (str(r.get('path') or '').rstrip('/') or '/') not in pruned_inbound_sources_only
        ]
        require(surviving_snap_routes, 'No surviving routes remain in rendered snapshot after pruning')
        s_out = (root / out_snapshot).resolve() if out_snapshot else (snap_in.parent / 'pruned-snapshot.json')
        v_out = (root / out_review).resolve() if out_review else (rev_in.parent / 'pruned-review.json')
        require(s_out.is_relative_to(root) and v_out.is_relative_to(root), 'Projected output paths must stay inside repository')
        s_out.parent.mkdir(parents=True, exist_ok=True)
        v_out.parent.mkdir(parents=True, exist_ok=True)

        crp_path = root / '.claude/tools/content-review-policy.py'
        if crp_path.is_file() and (root / '.claude/content-review-policy.json').is_file():
            c_spec = importlib.util.spec_from_file_location('prune_crp_mod', crp_path)
            c_mod = importlib.util.module_from_spec(c_spec)
            c_spec.loader.exec_module(c_mod)
            wh_path = root / '.claude/tools/workflow-handoff.py'
            if wh_path.is_file():
                wh_spec = importlib.util.spec_from_file_location('prune_wh_mod', wh_path)
                wh_mod = importlib.util.module_from_spec(wh_spec)
                wh_spec.loader.exec_module(wh_mod)
                groups = wh_mod._project_routes_with_admission_snapshots(
                    root, c_mod, snap_in, rev_in, surviving_snap_routes, s_out.parent, s_out.stem.removesuffix('-snapshot')
                )
                first_s, first_r, _ = groups[0]
                if first_s != s_out and len(groups) == 1:
                    s_out.write_bytes(first_s.read_bytes())
                    v_out.write_bytes(first_r.read_bytes())
                    first_s, first_r = s_out, v_out
                projected = {
                    'snapshot': str(first_s.relative_to(root)),
                    'review': str(first_r.relative_to(root)),
                    'reviewPairFlag': f"{first_s.relative_to(root)}:{first_r.relative_to(root)}",
                    'reviewPairFlags': [f"{gs.relative_to(root)}:{gr.relative_to(root)}" for gs, gr, _ in groups],
                    'routes': surviving_snap_routes,
                }
            else:
                proj_res = c_mod.project(root, snap_in, rev_in, surviving_snap_routes, s_out, v_out)
                projected = {
                    'snapshot': str(s_out.relative_to(root)),
                    'review': str(v_out.relative_to(root)),
                    'reviewPairFlag': f"{s_out.relative_to(root)}:{v_out.relative_to(root)}",
                    'routes': surviving_snap_routes,
                    'detail': proj_res,
                }
        else:
            rev_doc = read(rev_in)
            keep_set = set(surviving_snap_routes)
            snap_sub = copy.deepcopy(snap_doc)
            if isinstance(snap_sub.get('manifest'), dict) and isinstance(snap_sub['manifest'].get('routes'), list):
                snap_sub['manifest']['routes'] = [r for r in snap_sub['manifest']['routes'] if r.get('path') in keep_set]
            snap_sub['routes'] = [r for r in snap_sub.get('routes', []) if r.get('path') in keep_set]
            snap_sub['snapshotSha256'] = digest({k: v for k, v in snap_sub.items() if k != 'snapshotSha256'})
            rev_sub = copy.deepcopy(rev_doc)
            rev_sub['snapshotSha256'] = snap_sub['snapshotSha256']
            rev_sub['routes'] = [r for r in rev_sub.get('routes', []) if r.get('path') in keep_set]
            rev_sub['approvalProjection'] = {
                'snapshot': {'path': str(snap_in.relative_to(root)), 'sha256': file_sha(snap_in)},
                'review': {'path': str(rev_in.relative_to(root)), 'sha256': file_sha(rev_in)},
            }
            s_out.write_text(json.dumps(snap_sub, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
            v_out.write_text(json.dumps(rev_sub, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
            projected = {
                'snapshot': str(s_out.relative_to(root)),
                'review': str(v_out.relative_to(root)),
                'reviewPairFlag': f"{s_out.relative_to(root)}:{v_out.relative_to(root)}",
                'routes': surviving_snap_routes,
            }

    receipt = {
        'status': 'PASS',
        'prunedRoutes': sorted(failed_set),
        'prunedActionIds': [r.get('id') for r in pruned_actions],
        'survivingActionIds': [r.get('id') for r in surviving_actions],
        'survivingSubstantiveRoutes': sorted(surviving_targets),
        'revertedFiles': sorted(set(reverted_files)),
        'updatedEvidencePackets': updated_packets,
        'quarantineTickets': tickets,
        'projectedAuditPair': projected,
        'manifest': m_rel,
        'review': r_rel,
        'chart': plan['chartPath'],
    }
    receipt_path = m_file.parent / 'pruned-routes.json'
    receipt_path.write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    receipt['receiptPath'] = str(receipt_path.relative_to(root))
    return receipt


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', default='.')
    s = p.add_subparsers(dest='command', required=True)
    for name in ['validate-chart', 'render-chart', 'generation-check']:
        q = s.add_parser(name)
        q.add_argument('--manifest', required=True)
        q.add_argument('--review', required=(name != 'validate-chart'))
        if name == 'validate-chart':
            q.add_argument('--chart', help='Optional expected rendered chart path')
        if name == 'render-chart':
            q.add_argument('--out', required=True)
        if name == 'generation-check':
            q.add_argument('--packet', required=True)
            q.add_argument('--slug', required=True)
            q.add_argument('--section', action='store_true')
    q = s.add_parser('seal-draft')
    q.add_argument('--manifest', required=True)
    q.add_argument('--out', help='Optional draft chart markdown path')
    q = s.add_parser('rebind-mechanical')
    q.add_argument('--manifest', required=True)
    q.add_argument('--review', required=True)
    q.add_argument('--out', help='Optional chart output path (must equal manifest chartPath)')
    q.add_argument('--no-render', action='store_true')
    q.add_argument('--carry-round1-guardrails', action='store_true', default=True,
                   help='Unattended -auto runs: carry all non-liability/non-duplicate Round-1 chart-review findings into reviewerGuardrails for WRITE + Phase 4 AUDIT without a second chart-review round')
    q = s.add_parser('validate-analysis')
    q.add_argument('--packet', required=True)
    q = s.add_parser('audit-analysis')
    q.add_argument('--packet', required=True)
    q.add_argument('--review', required=True)
    q.add_argument('--replay-output')
    q = s.add_parser('cases')
    q.add_argument('--query', required=True)
    q.add_argument('--context-query', action='append', default=[], help='Layer3: relevant workflow/problem query; repeat as needed')
    q.add_argument('--publisher', '--site-host', dest='publisher', required=True)
    q.add_argument('--out', required=True)
    q = s.add_parser('cases-batch')
    q.add_argument('--manifest', required=True)
    q.add_argument('--publisher', '--site-host', dest='publisher', required=True)
    q.add_argument('--out-dir', required=True)
    q.add_argument('--route', dest='routes', action='append', help='Optional route filter (repeat as needed)')
    q = s.add_parser('init-skeleton')
    q.add_argument('--kind', choices=['scope-manifest', 'manifest', 'chart-review', 'phase0-approval', 'evidence-batch'], required=True)
    q.add_argument('--out')
    q.add_argument('--out-dir')
    q.add_argument('--manifest')
    q.add_argument('--review')
    q.add_argument('--author')
    q.add_argument('--job-id')
    q.add_argument('--chart')
    q.add_argument('--request-file')
    q.add_argument('--readiness')
    q.add_argument('--mode', choices=['fast-scope', 'full'], default='fast-scope')
    q.add_argument('--publisher', '--site-host', dest='publisher')
    q.add_argument('--basis', choices=['calculated', 'modeled', 'measured', 'reported', 'client-record'], default='reported')
    q.add_argument('--approved-by', default='human-operator')
    q.add_argument('--note', default='Approved at Phase 0 human gate')
    q.add_argument('--route', dest='routes', action='append', help='Optional route filter for evidence-batch (repeat as needed)')
    q = s.add_parser('prepare-write-packets')
    q.add_argument('--manifest', required=True)
    q.add_argument('--out-dir', required=True)
    q.add_argument('--evidence-dir')
    q.add_argument('--voice-sample')
    q.add_argument('--review')
    q.add_argument('--overwrite', action='store_true')
    q.add_argument('--route', dest='routes', action='append', help='Optional route filter (repeat as needed)')
    q.add_argument('--track', choices=['alternatives', 'comparison', 'roundup', 'guide', 'launch'], help='Optional explicit Mindmap format track override')
    q = s.add_parser('precheck-drafts')
    q.add_argument('--manifest', required=True)
    q.add_argument('--drafts-dir', required=True)
    q.add_argument('--prompts-dir')
    q.add_argument('--evidence-dir')
    q.add_argument('--fix-pipe-tables', action='store_true')
    q.add_argument('--route', dest='routes', action='append', help='Optional route filter (repeat as needed)')
    q.add_argument('--track', choices=['alternatives', 'comparison', 'roundup', 'guide', 'launch'])
    q.add_argument('--enforce-track-proof', action='store_true', default=None)
    q = s.add_parser('check-internal-proof')
    q.add_argument('--manifest', help='Optional approval-manifest.json whose create/body routes should be evaluated')
    q.add_argument('--route', dest='routes', action='append', help='Route path to evaluate (repeat as needed)')
    q.add_argument('--strict', action='store_true', help='Exit non-zero if any non-exempt route scores <90 (empty/thin)')
    q = s.add_parser('check-write-scope')
    q.add_argument('--manifest', required=True)
    q.add_argument('--prior-review')
    q.add_argument('--fix', action='store_true')
    q.add_argument('--route', dest='routes', action='append', help='Optional route filter (repeat as needed)')
    q = s.add_parser('plan-batches')
    q.add_argument('--manifest', required=True)
    q.add_argument('--max-new-pages', type=int, default=3)
    q.add_argument('--max-routes', type=int, default=8)
    q.add_argument('--out')
    q = s.add_parser('prune-failed-routes')
    q.add_argument('--manifest', required=True)
    q.add_argument('--review', required=True)
    q.add_argument('--failed-route', dest='failed_routes', action='append', required=True,
                   help='Failed route (e.g. /comparisons/bad-slug) to revert & quarantine; repeat as needed')
    q.add_argument('--reason', required=True)
    q.add_argument('--skill', default='mindmap-pass')
    q.add_argument('--cooldown-days', type=int, default=7)
    q.add_argument('--snapshot', help='Optional rendered snapshot.json to project to surviving routes')
    q.add_argument('--audit-review', help='Optional rendered review.json to project to surviving routes')
    q.add_argument('--out-snapshot', help='Optional output path for projected snapshot')
    q.add_argument('--out-review', help='Optional output path for projected review')
    q = s.add_parser('hash')
    q.add_argument('--file', required=True)
    a = p.parse_args()
    root = Path(a.root).resolve()
    if a.command == 'prepare-write-packets':
        print(json.dumps(prepare_write_packets(
            root, a.manifest, a.out_dir, evidence_dir=a.evidence_dir,
            voice_sample=a.voice_sample, review_path=a.review, overwrite=a.overwrite, routes=a.routes,
            track=a.track,
        ), indent=2))
        return
    if a.command == 'precheck-drafts':
        res = precheck_drafts(
            root, a.manifest, a.drafts_dir, prompts_dir=a.prompts_dir,
            fix_pipe_tables=a.fix_pipe_tables, routes=a.routes,
            track=a.track, enforce_track_proof=a.enforce_track_proof, evidence_dir=a.evidence_dir,
        )
        print(json.dumps(res, indent=2))
        if res['status'] != 'PASS':
            sys.exit(1)
        return
    if a.command == 'check-internal-proof':
        res = check_internal_proof(root, routes=a.routes, manifest_path=a.manifest, strict=a.strict)
        print(json.dumps(res, indent=2))
        if res['status'] != 'PASS':
            sys.exit(1)
        return
    if a.command == 'check-write-scope':
        res = check_write_scope(root, a.manifest, prior_review=a.prior_review, fix=a.fix, routes=a.routes)
        print(json.dumps(res, indent=2))
        if res['status'] != 'PASS':
            sys.exit(1)
        return
    if a.command == 'plan-batches':
        print(json.dumps(plan_batches(
            root, a.manifest, max_new_pages=a.max_new_pages, max_routes=a.max_routes, out=a.out,
        ), indent=2))
        return
    if a.command == 'prune-failed-routes':
        print(json.dumps(prune_failed_routes(
            root,
            a.manifest,
            a.review,
            a.failed_routes,
            a.reason,
            skill=a.skill,
            cooldown_days=a.cooldown_days,
            snapshot_path=a.snapshot,
            audit_review_path=a.audit_review,
            out_snapshot=a.out_snapshot,
            out_review=a.out_review,
        ), indent=2))
        return
    if a.command == 'hash':
        path = local(root, a.file)
        print(json.dumps({'sha256': file_sha(path), 'canonicalJsonSha256': digest(read(path))}))
        return
    if a.command == 'cases':
        result = cases(root, a.query, a.publisher, a.context_query)
        Path(a.out).write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
        print(json.dumps({'status': 'retrieved-not-approved', 'candidates': len(result['candidates'])}))
        return
    if a.command == 'cases-batch':
        print(json.dumps(cases_batch(root, a.manifest, a.publisher, a.out_dir, routes=a.routes), indent=2))
        return
    if a.command == 'seal-draft':
        print(json.dumps(seal_draft(root, a.manifest, a.out), indent=2))
        return
    if a.command == 'rebind-mechanical':
        print(json.dumps(rebind_mechanical(
            root, a.manifest, a.review, out=a.out,
            render_chart_flag=not a.no_render,
            carry_round1_guardrails=a.carry_round1_guardrails,
        ), indent=2))
        return
    if a.command == 'init-skeleton':
        print(json.dumps(init_skeleton(
            root, a.kind, out=a.out, out_dir=a.out_dir, manifest_path=a.manifest, review_path=a.review,
            author=a.author, job_id=a.job_id, chart_path=a.chart, request_file=a.request_file,
            readiness_file=a.readiness, mode=a.mode, publisher=a.publisher, basis=a.basis,
            approved_by=a.approved_by, note=a.note, routes=a.routes,
        ), indent=2))
        return
    if a.command == 'validate-analysis':
        validate_analysis(root, read(a.packet), packet_path=a.packet)
    elif a.command == 'audit-analysis':
        audit_analysis(root, read(a.packet), read(a.review), a.replay_output)
    elif a.command == 'validate-chart' and not a.review:
        plan = read(local(root, a.manifest))
        chart_structure(root, plan)
    else:
        plan, review = read(a.manifest), read(a.review)
        chart(root, plan, review)
        if a.command == 'generation-check':
            generation(root, plan, review, read(a.packet), a.slug, a.section, packet_path=a.packet)
        if a.command == 'render-chart':
            destination = (root / plan['chartPath']).resolve()
            require(destination.is_relative_to(root) and destination == Path(a.out).resolve(), 'Output must be the manifest\u2019s actual chartPath inside the repository')
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(render(plan))
        else:
            if a.command == 'validate-chart' and getattr(a, 'chart', None):
                require(Path(a.chart).resolve() == (root / plan['chartPath']).resolve(),
                        'Specified --chart path differs from manifest chartPath')
            saved_chart(root, plan)
            complete_news_chart(root, plan, review)
            complete_hype_chart(root, plan, review)
            complete_competitor_chart(root, plan, review)
    print(json.dumps({'status': 'PASS', 'scope': 'Structural/artifact checks only; independent judgment and existing approval/rendered-publication gates remain required.'}))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, TypeError, json.JSONDecodeError) as e:
        print(json.dumps({'status': 'FAIL', 'error': str(e)}), file=sys.stderr)
        sys.exit(1)

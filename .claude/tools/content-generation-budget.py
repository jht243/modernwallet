"""Reserve Mindmap generation work before a provider request; preserve native review journals."""
import fcntl
import hashlib
import importlib.util
import json
from pathlib import Path
import os

def read(p):
    return json.loads(Path(p).read_bytes())

def load_policy(root):
    spec=importlib.util.spec_from_file_location('generation_review_policy',root/'.claude/tools/content-review-policy.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

def scope(root,args):
    manifest=getattr(args,'mindmap_manifest',None)
    if not manifest:
        return None
    plan=read(manifest);rev_job=read(args.mindmap_review).get('jobId');job=rev_job or plan.get('jobId')
    if not job or (rev_job and plan.get('jobId') and plan.get('jobId')!=rev_job):
        raise ValueError('Use the same original canonical jobId in the approved manifest and actual independent preparation review; resume that job before generation')
    targets={row['target']:row for row in plan['actions']}
    matched=[(route,row) for route,row in targets.items()
             if args.slug==route.rstrip('/').rsplit('/',1)[-1]
             or args.slug.startswith(route.rstrip('/').rsplit('/',1)[-1]+'--')]
    if not job or len(matched)!=1:
        raise ValueError('Use the approved canonical job and page identity before generation')
    route,row=matched[0]
    return job,route,row

def _restore_durable_route(root,route,policy):
    durable_path=root/'.claude/tools/content-review-durable.py'
    if not durable_path.is_file() or not (root/'.claude/tools/workflow-control-store.py').is_file():return
    try:
        hosts=policy.policy(root).get('canonicalHosts') or []
        if not hosts:return
        spec=importlib.util.spec_from_file_location('budget_durable_restore',durable_path)
        durable=importlib.util.module_from_spec(spec);spec.loader.exec_module(durable)
        durable.restore(root,policy.Journal(root,'https://'+hosts[0],route))
    except Exception:
        return

def current_cycle(root,route,policy):
    route = route.rstrip('/') or '/'
    _restore_durable_route(root,route,policy)  # The review journal stores canonical routes without trailing slashes.
    found=[]
    for path in (root/'reports/content-review-journals').glob('*.jsonl'):
        with path.open() as stream:
            first=stream.readline()
        if not first:
            continue
        identity=json.loads(first)['identity']
        if identity['siteId']!=policy.policy(root)['siteId'] or identity['route']!=route:
            continue
        with policy.Journal(root,identity['canonicalBase'],route) as journal:
            if journal.cycle:
                found.append(journal.cycle)
    if len(found)>1:
        raise ValueError('Resolve ambiguous canonical review identity before paid generation')
    return found[0] if found else None

def claim_limit(root,args,text):
    selected=scope(root,args)
    if selected is None:
        return None
    _,_,row=selected;policy=load_policy(root)
    level=policy.profile(root,{'text':text},row.get('claimCategories',[]),row.get('reviewProfile'))
    assessment = row.get('riskAssessment') or {}
    # Standby claim-check passes cannot use an assessment from a different draft.
    current_text = policy.claim_text({'text': text})
    if assessment.get('textSha256') != policy.sha(current_text.encode()):
        assessment = None
    return policy.audit_limit(policy.policy(root), level, assessment)

def _candidate_search_sites(root, policy, args=None):
    import re
    from urllib.parse import urlsplit
    raw = [os.environ.get('SEARCH_SITE', '')]
    try:
        raw.extend(policy.policy(root).get('canonicalHosts') or [])
    except Exception:
        pass
    manifest = getattr(args, 'mindmap_manifest', None) if args is not None else None
    if manifest and Path(manifest).is_file():
        try:
            host = urlsplit(str(read(manifest).get('canonicalBase') or '')).hostname or ''
            raw.append(host)
        except Exception:
            pass
    leases_dir = root / '.git/search-gap-recovery/leases'
    if leases_dir.is_dir():
        for lf in leases_dir.glob('*.json'):
            try:
                raw.append(str(read(lf).get('site') or ''))
            except Exception:
                pass
    cleaned = {s.strip().lower().removeprefix('www.').rstrip('.') for s in raw if isinstance(s, str) and s.strip()}
    return sorted(s for s in cleaned if re.fullmatch(r'[a-z0-9.-]+\.[a-z]{2,}', s))


def _job_matches_row(old_job_id, row):
    run_id = str(row.get('run_id') or '')
    if old_job_id == run_id:
        return True
    is_sg = lambda j: isinstance(j, str) and (j.startswith(('search-gap-', 'sg-')) or 'search-gap' in j.lower())
    # 'journal:'/'swept:' entries come from an auto-close evidence sweep and can name a
    # concurrent foreign job; they never prove Search Gap ownership of a non-Search-Gap job.
    recorded = {v for cp in (row.get('checkpoints') or []) if isinstance(cp, dict)
                for k, v in (cp.get('canonicalJobs') or {}).items() if isinstance(v, str)
                and (not str(k).startswith(('journal:', 'swept:')) or is_sg(v))}
    if old_job_id in recorded:
        return True
    if is_sg(old_job_id):
        if len(run_id) >= 8 and run_id[:8] in old_job_id:
            return True
        try:
            cids = [str(c.get('id') or '') for c in (json.loads(row.get('packet_text') or '{}').get('candidates') or [])]
        except Exception:
            cids = []
        if any(len(cid) >= 12 and cid[:12] in old_job_id for cid in cids):
            return True
    return False


def _resolve_budget_supabase_env(root):
    url = os.environ.get('SUPABASE_URL', '').strip().rstrip('/')
    svc = os.environ.get('SUPABASE_SERVICE_ROLE_KEY', '').strip()
    if url and svc:
        return url, svc
    vals = {}
    for p in (root / '.claude/routines.config', root / '.claude/secrets.env', root / '.env.local', root / '.env', Path.home() / '.claude/secrets.env'):
        try:
            if not p.is_file(): continue
            for raw in p.read_text(errors='ignore').splitlines():
                line = raw.strip()
                if not line or line.startswith('#') or '=' not in line: continue
                if line.startswith('export '): line = line[7:].strip()
                k, _, v = line.partition('=')
                k = k.strip(); v = v.strip()
                if len(v) >= 2 and v[0] == v[-1] and v[0] in ('"', "'"): v = v[1:-1]
                if k and v and k not in vals: vals[k] = v
        except OSError:
            continue
    url = (url or vals.get('SUPABASE_URL') or vals.get('NEXT_PUBLIC_SUPABASE_URL') or vals.get('PUBLIC_SUPABASE_URL') or '').strip().rstrip('/')
    svc = (svc or vals.get('SUPABASE_SERVICE_ROLE_KEY') or '').strip()
    return url, svc


def _search_gap_job_closed_for_restart(root, old_job_id, route, policy, args=None):
    """Allow a fresh Search Gap job to reserve generation when the prior Search Gap job that reserved
    this route was owner-closed or parked without publishing this route, no matching job is active,
    and no matching or later job already published this route."""
    import urllib.parse, urllib.request
    url, svc_key = _resolve_budget_supabase_env(root)
    if not url or not svc_key or not isinstance(old_job_id, str) or not old_job_id:
        return False
    sites = _candidate_search_sites(root, policy, args=args)
    if not sites:
        return False
    params = urllib.parse.urlencode({
        'site': 'in.(' + ','.join(sites) + ')',
        'status': 'in.(active,complete,owner-closed,parked)',
        'select': 'site,run_id,status,checkpoints,parked,packet_text,created_at',
        'order': 'created_at.desc',
        'limit': '200',
    })
    req = urllib.request.Request(
        url + '/rest/v1/search_gap_jobs?' + params,
        headers={'apikey': svc_key, 'Authorization': 'Bearer ' + svc_key},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            rows = json.loads(resp.read() or b'[]')
    except Exception:
        return False
    if not isinstance(rows, list):
        return False
    norm_route = route.rstrip('/') or '/'
    closed_match = False
    for row in rows:
        if not isinstance(row, dict) or not _job_matches_row(old_job_id, row):
            continue
        status = row.get('status')
        if status == 'active' or status == 'complete':
            return False
        pub_paths = {str(p).rstrip('/') or '/'
                     for paths in ((row.get('parked') or {}).get('published') or {}).values()
                     for p in (paths or []) if isinstance(p, str)}
        if norm_route in pub_paths:
            return False
        if status in ('owner-closed', 'parked'):
            closed_match = True
    return closed_match


def _now_iso_utc():
    import datetime as _dt
    return _dt.datetime.now(_dt.timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')

def _prior_job_stale_or_quarantined(root,state,route,cycle):
    import datetime as _dt
    old_job=str(state.get('jobId') or '')
    q_path=root/'.claude/tools/quarantine.py'
    if q_path.is_file():
        try:
            spec=importlib.util.spec_from_file_location('budget_quarantine',q_path)
            q_mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(q_mod)
            for t in q_mod.load_active_tickets(root):
                if t.get('itemId')==old_job or (route.rstrip('/') or '/') in {(str(r).rstrip('/') or '/') for r in (t.get('routes') or []) if r}:
                    return True
        except Exception:
            pass
    if cycle and cycle.get('jobId')==old_job and cycle.get('status')=='published':
        return True
    stamp=state.get('updatedAt')
    if not isinstance(stamp,str) or not stamp:
        return True  # Legacy undated reservation from a finished prior container
    try:
        ts=_dt.datetime.fromisoformat(stamp.replace('Z','+00:00'))
        if ts.tzinfo is None:ts=ts.replace(tzinfo=_dt.timezone.utc)
        return (_dt.datetime.now(_dt.timezone.utc)-ts).total_seconds()>(2700 if cycle is None else 21600)
    except ValueError:
        return True


def reserve(root,args,operation):
    selected=scope(root,args)
    if selected is None:
        return
    job,route,row=selected;policy=load_policy(root)
    key=hashlib.sha256(json.dumps([policy.policy(root)['siteId'],route]).encode()).hexdigest()
    directory=root/'reports/workflow-generation-budgets';directory.mkdir(parents=True,exist_ok=True)
    path=directory/(key+'.json')
    with (directory/(key+'.lock')).open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        if path.exists():
            state=read(path)
        else:
            parent=Path(args.mindmap_manifest).resolve().parent
            slug=route.rstrip('/').rsplit('/',1)[-1]
            drafts=[p for suffix in ('.json','.md') for p in parent.glob('**/drafts*/'+slug+suffix)]
            state={'jobId':job,'route':route,'generated':['full'] if drafts else [],'repairs':[],'previousJobs':[]}
        def admit(state):
            cycle=None
            if state['jobId']!=job:
                cycle=current_cycle(root,route,policy)
                restarted=((cycle is None or cycle['status']=='published') and _search_gap_job_closed_for_restart(root,state['jobId'],route,policy,args)) or _prior_job_stale_or_quarantined(root,state,route,cycle)
                if not restarted and (not cycle or cycle['jobId']!=state['jobId'] or cycle['status']!='published'):
                    raise ValueError('Resume the unfinished original page job; a new job cannot restart paid generation')
                state={'jobId':job,'route':route,'generated':[],'repairs':[],
                       'previousJobs':state['previousJobs']+[{k:v for k,v in state.items() if k!='previousJobs'}]}
            if operation=='repair':
                cycle=cycle or current_cycle(root,route,policy)
                if not cycle or cycle['jobId']!=job or cycle['status']!='needs-fix':
                    raise ValueError('A paid repair needs the actual failed independent review')
                last=cycle['rounds'][-1]
                if last['status']!='complete' or last['verdict']!='FAIL' or last['number']>=cycle.get('maximumRounds', policy.LIMITS[cycle['profile']]):
                    raise ValueError('No independent review slot remains for this repair')
                report=last['reportObjectSha256']
                if report in state['repairs'] or len(state['repairs'])>=2:
                    raise ValueError('This repair was already reserved or the repair budget is exhausted')
                state['repairs'].append(report)
            else:
                unit='full' if operation=='write' or row.get('bucket')=='create new content' else args.slug
                if 'full' in state['generated'] or unit in state['generated']:
                    cycle=cycle or current_cycle(root,route,policy)
                    stale_same=_prior_job_stale_or_quarantined(root,state,route,cycle)
                    slug_tail=route.rstrip('/').rsplit('/',1)[-1] if unit=='full' else unit
                    verified_drafts=[
                        p for sfx in ('.json','.md') for p in ((root/'reports').glob('**/*'+slug_tail+sfx) if (root/'reports').is_dir() else ())
                        if any(seg.startswith(('drafts','sections')) for seg in p.parts)
                        and ((p.parent/(p.name+'.meta.json')).is_file() or p.with_suffix('.meta.json').is_file())
                    ]
                    if not stale_same:
                        if verified_drafts:
                            hint=str(verified_drafts[0].relative_to(root))
                            raise ValueError('Generation already reserved. Resume retained verified draft at '+hint+'; do not regenerate into a different directory')
                        raise ValueError(
                            'Generation already reserved. If resuming after an interrupted container left no verified draft on disk, run sanctioned release: '
                            'python3 .claude/tools/content-generation-budget.py release-unverified --mindmap-manifest <manifest> --mindmap-review <review> --slug ' + str(args.slug)
                        )
                    state={'jobId':job,'route':route,'generated':[u for u in state.get('generated',[]) if u not in ('full',unit)],'repairs':state.get('repairs',[]),
                           'previousJobs':state.get('previousJobs',[])+[{k:v for k,v in state.items() if k!='previousJobs'}]}
                state['generated'].append(unit)
            state['updatedAt']=_now_iso_utc()
            return state
        cloud = os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID') or os.environ.get('CLAUDE_CODE_REMOTE','').lower() in ('1','true')
        if cloud:
            spec=importlib.util.spec_from_file_location('generation_checkpoint',root/'.claude/tools/workflow-control-store.py')
            module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
            def save_remote(snapshot):
                budgets=snapshot.setdefault('generationBudgets',{})
                previous=budgets.get(key,state)
                if len(state['generated'])+len(state['repairs'])>len(previous['generated'])+len(previous['repairs']):
                    raise ValueError('Recover divergent generation history before another provider request')
                budgets[key]=admit(previous)
                return budgets[key]
            state=module.Store(root).mutate(save_remote)
        else:
            state=admit(state)
        tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(state,indent=2)+'\n');os.replace(tmp,path)


def release_unverified(root, args):
    selected = scope(root, args)
    if selected is None:
        raise ValueError('Specify --mindmap-manifest, --mindmap-review, and --slug for the approved page/section')
    job, route, row = selected
    policy = load_policy(root)
    cycle = current_cycle(root, route, policy)
    if cycle and cycle.get('status') == 'published':
        raise ValueError('Route is already published; reservation cannot be released')
    unit = 'full' if row.get('bucket') == 'create new content' else args.slug
    slug_tail = route.rstrip('/').rsplit('/', 1)[-1] if unit == 'full' else unit
    verified_drafts = [
        p for sfx in ('.json', '.md') for p in ((root / 'reports').glob('**/*' + slug_tail + sfx) if (root / 'reports').is_dir() else ())
        if any(seg.startswith(('drafts', 'sections')) for seg in p.parts)
        and ((p.parent / (p.name + '.meta.json')).is_file() or p.with_suffix('.meta.json').is_file())
    ]
    if verified_drafts:
        raise ValueError('Verified draft already exists at ' + str(verified_drafts[0].relative_to(root)) + '; resume it rather than releasing')
    key = hashlib.sha256(json.dumps([policy.policy(root)['siteId'], route]).encode()).hexdigest()
    directory = root / 'reports/workflow-generation-budgets'
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / (key + '.json')
    with (directory / (key + '.lock')).open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        state = read(path) if path.exists() else {'jobId': job, 'route': route, 'generated': [], 'repairs': [], 'previousJobs': []}
        def _clear(cur):
            if cur.get('jobId') != job:
                raise ValueError('Reservation belongs to a different jobId (' + str(cur.get('jobId')) + '); cannot release from ' + str(job))
            return {
                'jobId': job,
                'route': route,
                'generated': [u for u in cur.get('generated', []) if u not in ('full', unit)],
                'repairs': cur.get('repairs', []),
                'previousJobs': cur.get('previousJobs', []) + [{k: v for k, v in cur.items() if k != 'previousJobs'}],
                'updatedAt': _now_iso_utc(),
            }
        cloud = os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID') or os.environ.get('CLAUDE_CODE_REMOTE', '').lower() in ('1', 'true')
        if cloud and (root / '.claude/tools/workflow-control-store.py').is_file():
            spec = importlib.util.spec_from_file_location('generation_checkpoint_rel', root / '.claude/tools/workflow-control-store.py')
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            def save_remote(snapshot):
                budgets = snapshot.setdefault('generationBudgets', {})
                budgets[key] = _clear(budgets.get(key, state))
                return budgets[key]
            state = module.Store(root).mutate(save_remote)
        else:
            state = _clear(state)
        tmp = path.with_suffix('.tmp')
        tmp.write_text(json.dumps(state, indent=2) + '\n')
        os.replace(tmp, path)
    return {'status': 'released-unverified', 'jobId': job, 'route': route, 'unit': unit, 'remainingGenerated': state['generated']}


def _cli_main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description='Manage Mindmap/fleet content generation reservations safely.')
    sub = ap.add_subparsers(dest='cmd', required=True)
    rel = sub.add_parser('release-unverified', help='Sanctioned release of a consumed reservation ONLY when no verified .meta.json draft exists on disk')
    rel.add_argument('--root', default='.')
    rel.add_argument('--mindmap-manifest', required=True)
    rel.add_argument('--mindmap-review', required=True)
    rel.add_argument('--slug', required=True)
    args = ap.parse_args(argv)
    if args.cmd == 'release-unverified':
        res = release_unverified(Path(args.root).resolve(), args)
        print(json.dumps(res))
        return 0
    return 1


if __name__ == '__main__':
    import sys as _sys
    raise SystemExit(_cli_main())

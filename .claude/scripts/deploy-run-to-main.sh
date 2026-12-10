#!/usr/bin/env bash
#
# deploy-run-to-main.sh — land ONLY the current run's commits onto latest origin/main.
#
# WHY THIS EXISTS
# ---------------
# The old deploy path was:
#     git fetch origin main && git rebase origin/main && git push origin HEAD:main
# `git rebase origin/main` replays EVERY commit on the current branch that is not yet on
# main. That is fine when the routine runs on a branch forked cleanly from main. But when
# a routine runs on a branch that already carries ANOTHER routine's commits (a shared or
# stale worktree branch — e.g. `worktree-agent-*`), the rebase drags those foreign commits
# along and collides with the unrelated work they touch on a concurrently-moving main.
# Result: 30+ spurious conflicts, the deploy aborts, and the run's content is stranded on
# an ephemeral branch needing a manual merge.
#   (See the 2026-07-20 comparison-content-auto failure: the branch also held that night's
#    podcast-pain-pass commits, forked ~30 commits behind current main.)
#
# THE FIX
# -------
# Pin the branch tip at run START (`mark`), then at deploy replay ONLY the commits this run
# added onto the LATEST origin/main. When RUN_BASE is already published, normal rebase
# excludes main history merged during the run; otherwise `--onto` excludes unpublished
# foreign history below RUN_BASE. Any inherited
# / foreign commits below RUN_BASE are never touched — they are another routine's problem to
# ship from its own run. On a genuine content conflict we ABORT (never force-push main); the
# unattended caller preserves the branch/pending work and reports a genuine failure.
# Existing permitted targeted corrections/reviews can resume; no operator is assumed.
#
# USAGE
# -----
#   .claude/scripts/deploy-run-to-main.sh mark   # call ONCE at run start, before any commit
#   .claude/scripts/deploy-run-to-main.sh push   # call at deploy time; lands this run's work
#   .claude/scripts/deploy-run-to-main.sh land   # same as push, but ships this run's commits to a
#                                                # claude/land/* branch and waits for the repo's
#                                                # "Land routine branch" workflow (.github/workflows/land.yml)
#                                                # to merge it into main (the publisher routines use this).
#
# GENERATED-FILE CONFLICTS
#   A conflict confined to the files listed in .claude/scripts/deploy-regenerable.txt (e.g.
#   public/search-index.json) is not a real overlap: the file is rebuilt from the merged
#   tree and the rebase continues. See the GENERATED FILES block below.
#
# EXIT CODES (push)
#   0  pushed to main
#   3  could not land cleanly (a conflict outside deploy-regenerable.txt, or a repeatedly-moving base) -> caller does the safe
#      preserved-branch failure report. NEVER force-push main or wait for an operator.
#   4  .claude/scripts/deploy-precheck.sh rejected the merged tree -> nothing pushed; fix the
#      reported file (or drop the bad row), commit, and run push again.
#   5  (land only) the claude/land/* branch is pushed but the workflow has not merged it within
#      LAND_DEADLINE seconds (default 600) -> check the repo's Actions tab; nothing is lost. Exit 5
#      also comes promptly when land-run-status.py verifies a terminal failure of this attempt's own
#      land run (failure, cancelled, timed_out, action_required, startup_failure, stale).
#
# EXIT CODES (verify)
#   0  every URL is live (200, needle present)
#   1  deadline passed and the host's latest build is NOT failed (slow build / propagation)
#   6  the host's latest build FAILED on a build gate or compile error. The gate's own output is
#      printed (file, line, cell). Fix THAT in this run, commit, land, verify again. Needs
#      RENDER_API_KEY and .claude/scripts/render-deploy-status.sh; without them verify can only
#      see a 404 and falls back to exit 1 (2026-10-19: 6 failed builds in a row were reported
#      as "host stalled" because nothing read the build log).
#   7  the host's latest build failed on infrastructure (clone/auth/registry); verify already
#      asked Render for a fresh build once and it failed again -> report it, nothing to fix in code.
#
set -uo pipefail

branch="$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo HEAD)"
# Per-branch state file so concurrent routines on different branches never collide.
key="$(printf '%s' "$branch" | tr '/ :' '___')"
base_file="$(git rev-parse --git-dir)/run-base-${key}"

cmd="${1:-}"
# `land` is `push` with a different destination: a claude/land/* branch that GitHub merges.
target="main"
if [ "$cmd" = "land" ]; then cmd="push"; target="land"; fi

# GENERATED FILES — rebuilt from other tracked files, never hand-edited. Every content
# routine regenerates them, so two concurrent runs ALWAYS conflict on them even when
# their real changes don't overlap (2026-10-10 layer3labs x-trends: the only conflict was
# public/search-index.json, after another run had removed 34 pages on main). For these
# the correct merge is "regenerate from the merged tree", so a conflict confined to them
# is resolved automatically; a conflict on ANY other path still aborts (exit 3).
#
# Which files are generated differs per repo, so the list lives in THIS repo's
# .claude/scripts/deploy-regenerable.txt (this script is identical across the fleet). One rule per
# line, `glob|command`, in the order the commands must run (sitemaps before the search
# index that reads them). '#' starts a comment. No file -> no auto-resolve (old behavior).
#   public/search-index.json|node scripts/build_search_index.mjs
REGEN_FILE="$(git rev-parse --show-toplevel 2>/dev/null || pwd)/.claude/scripts/deploy-regenerable.txt"
REGEN_GLOBS=(); REGEN_CMDS=()
if [ -f "$REGEN_FILE" ]; then
  while IFS= read -r line || [ -n "$line" ]; do
    line="${line%%#*}"; line="$(printf '%s' "$line" | sed -E 's/^[[:space:]]+|[[:space:]]+$//g')"
    case "$line" in *"|"*) REGEN_GLOBS+=("${line%%|*}"); REGEN_CMDS+=("${line#*|}") ;; esac
  done < "$REGEN_FILE"
fi

is_regenerable() {
  local i
  # URL-aware three-way merging preserves independent sitemap additions/deletions.
  # The helper refuses ambiguous edits; this does not permit arbitrary XML merges.
  case "$1" in public/sitemap*.xml)
    [ -f .claude/scripts/merge-sitemap.py ] && return 0 ;;
  esac
  case "$1" in data/pages.generated.ts)
    [ -f .claude/scripts/merge-pages-generated.py ] && return 0 ;;
  esac
  case "$1" in data/*-new.ts|data/comparisons-alternatives-*.ts)
    [ -f .claude/scripts/merge-ts-entries.py ] && return 0 ;;
  esac
  case "$1" in reports/*.jsonl|reports/*/*.jsonl|reports/*/*/*.jsonl)
    return 0 ;;
  esac
  case "$1" in src/utils/reviewerNotes.ts|src/data/reviewer-notes.ts|lib/reviewer-notes.ts|src/reviewer_notes.py)
    return 0 ;;
  esac
  case "$1" in data/alternatives-pages.json|src/data/alternatives-daily.json)
    return 0 ;;
  esac
  case "$1" in
    scripts/paid_placements/ledger.json|scripts/paid_placements/fix-queue.json|scripts/paid_placements/upsell-queue.json|scripts/paid_placements/profiles.json|scripts/paid_placements/split-balances.json|scripts/paid_placements/agreed-rescues.json|scripts/agency/packs.json|scripts/agency/upsells.json)
      [ -f scripts/paid_placements/merge_queues.py ] && return 0 ;;
  esac
  for i in "${!REGEN_GLOBS[@]}"; do
    # shellcheck disable=SC2053
    [[ "$1" == ${REGEN_GLOBS[$i]} ]] && return 0
  done
  return 1
}

# Resolve a stopped rebase when every conflicted path is regenerable: take main's copy of
# each (so a generator that reads its own output never sees conflict markers), run every
# rule's command in file order on the merged tree, stage all generated outputs, continue.
# Loops because the rebase can stop again on a later commit. Non-zero = caller aborts.
resolve_generated() {
  local conflicted f i ran n=0 need_regen="" need_queue_merge=""
  while [ -d "$(git rev-parse --git-path rebase-merge)" ] || [ -d "$(git rev-parse --git-path rebase-apply)" ]; do
    n=$((n + 1)); [ "$n" -le 50 ] || { echo "[deploy] rebase still stopped after 50 resolve rounds" >&2; return 1; }
    conflicted="$(git diff --name-only --diff-filter=U)"
    if [ -z "$conflicted" ]; then
      # Stopped with nothing unmerged (e.g. a regenerated commit came out empty).
      GIT_EDITOR=true git rebase --continue >/dev/null 2>&1 || GIT_EDITOR=true git rebase --skip || return 1
      continue
    fi
    for f in $conflicted; do
      is_regenerable "$f" || { echo "[deploy] non-generated conflict: $f" >&2; return 1; }
    done
    need_regen=""
    need_queue_merge=""
    for f in $conflicted; do
      # In a rebase, --ours is the upstream side (latest main + already-replayed commits).
      case "$f" in
        public/sitemap*.xml)
          python3 .claude/scripts/merge-sitemap.py --index "$f" || return 1
          git add -- "$f" || return 1
          continue ;;
        data/pages.generated.ts)
          python3 .claude/scripts/merge-pages-generated.py --index "$f" || return 1
          git add -- "$f" || return 1
          continue ;;
        data/*-new.ts|data/comparisons-alternatives-*.ts)
          python3 .claude/scripts/merge-ts-entries.py --index "$f" || return 1
          git add -- "$f" || return 1
          continue ;;
        reports/*.jsonl|reports/*/*.jsonl|reports/*/*/*.jsonl)
          python3 - "$f" <<'MERGE_JSONL_PY' || return 1
import json, pathlib, subprocess, sys
rel = sys.argv[1]
def stage_lines(stage):
    p = subprocess.run(["git", "show", f":{stage}:{rel}"], capture_output=True, text=True)
    return [l for l in p.stdout.splitlines() if l.strip()] if p.returncode == 0 else []
base, ours, theirs = stage_lines(1), stage_lines(2), stage_lines(3)
def row_key(line):
    try:
        obj = json.loads(line)
        if isinstance(obj, dict) and obj.get("page") and obj.get("treated"):
            return (obj["page"], obj["treated"]), obj
    except Exception:
        pass
    return None, None
def covered(side):
    s_set = set(side)
    reverted_keys = {k for k, o in (row_key(l) for l in side) if k and o.get("status") == "reverted"}
    for bl in base:
        if bl in s_set:
            continue
        bk, bo = row_key(bl)
        if bk and bo.get("status") == "published" and bk in reverted_keys:
            continue
        return False
    return True
if not covered(ours) or not covered(theirs):
    sys.exit(1)
reverted_map = {}
for l in ours + theirs:
    k, o = row_key(l)
    if k and o.get("status") == "reverted":
        reverted_map[k] = l
seen, merged = set(), []
for line in ours + theirs:
    k, o = row_key(line)
    if k and k in reverted_map:
        line = reverted_map[k]
    if line not in seen:
        seen.add(line)
        merged.append(line)
pathlib.Path(rel).write_text(("\n".join(merged) + "\n") if merged else "", encoding="utf-8")
MERGE_JSONL_PY
          git add -- "$f" || return 1
          continue ;;
        src/utils/reviewerNotes.ts|src/data/reviewer-notes.ts|lib/reviewer-notes.ts|src/reviewer_notes.py)
          python3 - "$f" <<'MERGE_REVNOTES_PY' || return 1
import pathlib, re, subprocess, sys
rel = sys.argv[1]
def stage_text(stage):
    p = subprocess.run(["git", "show", f":{stage}:{rel}"], capture_output=True, text=True)
    return p.stdout if p.returncode == 0 else ""
base, ours, theirs = stage_text(1), stage_text(2), stage_text(3)
is_py = rel.endswith(".py")
empty_re = (
    re.compile(r'(REVIEWER_NOTES\s*(?::[^=]+)?=\s*\{)(\s*)(\})', re.S)
    if is_py else
    re.compile(r'(export const REVIEWER_NOTES\s*:\s*Record<[^>]+>\s*=\s*\{)(\s*)(\};?)', re.S)
)
block_re = (
    re.compile(r'(REVIEWER_NOTES\s*(?::[^=]+)?=\s*\{)(.*?)(\n\})', re.S)
    if is_py else
    re.compile(r'(export const REVIEWER_NOTES\s*:\s*Record<[^>]+>\s*=\s*\{)(.*?)(\n\};?)', re.S)
)
entry_re = re.compile(r'([ \t]+(?:"/[^"\n]*"|\'/[^\'\n]*\')\s*:\s*\{.*?\n[ \t]+\},?)', re.S)
def parse_entries(txt):
    em_empty = empty_re.search(txt)
    if em_empty:
        return em_empty, {}
    m = block_re.search(txt)
    if not m:
        return None, {}
    entries = {}
    for em in entry_re.finditer(m.group(2)):
        block = em.group(1)
        km = re.match(r'[ \t]+(["\'])(/[^"\']*)\1', block)
        if km:
            entries[km.group(2)] = block
    return m, entries
bm, b_ent = parse_entries(base)
om, o_ent = parse_entries(ours)
tm, t_ent = parse_entries(theirs)
if not om or not tm:
    sys.exit(1)
merged_keys = list(o_ent.keys())
for k in t_ent:
    if k not in merged_keys:
        merged_keys.append(k)
out_blocks = []
for k in merged_keys:
    if k in o_ent and k in t_ent and o_ent[k] != t_ent[k]:
        if bm and o_ent[k] == b_ent.get(k):
            out_blocks.append(t_ent[k])
        elif bm and t_ent[k] == b_ent.get(k):
            out_blocks.append(o_ent[k])
        else:
            sys.exit(1)
    elif k in t_ent and (k not in o_ent or (bm and o_ent[k] == b_ent.get(k))):
        out_blocks.append(t_ent[k])
    else:
        out_blocks.append(o_ent[k])
close_tok = om.group(3)
if out_blocks:
    if not close_tok.startswith("\n"):
        close_tok = "\n" + close_tok
    new_body = "\n" + "\n".join(b if b.rstrip().endswith(",") else b.rstrip() + "," for b in out_blocks)
else:
    new_body = ""
    close_tok = close_tok.lstrip("\n")
merged_text = ours[:om.start()] + om.group(1) + new_body + close_tok + ours[om.end():]
pathlib.Path(rel).write_text(merged_text, encoding="utf-8")
MERGE_REVNOTES_PY
          git add -- "$f" || return 1
          continue ;;
        data/alternatives-pages.json|src/data/alternatives-daily.json)
          python3 - "$f" <<'MERGE_JSON_PAGES_PY' || return 1
import json, pathlib, subprocess, sys
rel = sys.argv[1]
def stage_json(stage):
    p = subprocess.run(["git", "show", f":{stage}:{rel}"], capture_output=True, text=True)
    if p.returncode != 0 or not p.stdout.strip():
        return {"pages": []}
    return json.loads(p.stdout)
base, ours, theirs = stage_json(1), stage_json(2), stage_json(3)
if not all(isinstance(d, dict) and isinstance(d.get("pages"), list) for d in (base, ours, theirs)):
    sys.exit(1)
def key_of(item):
    if not isinstance(item, dict):
        return None
    return item.get("route") or item.get("slug")
def index_pages(doc):
    idx = {}
    for item in doc["pages"]:
        k = key_of(item)
        if not k or k in idx:
            sys.exit(1)
        idx[k] = item
    return idx
b_idx, o_idx, t_idx = index_pages(base), index_pages(ours), index_pages(theirs)
order = list(o_idx.keys()) + [k for k in t_idx if k not in o_idx]
merged_pages = []
for k in order:
    in_o, in_t, in_b = k in o_idx, k in t_idx, k in b_idx
    if in_o and in_t:
        if o_idx[k] == t_idx[k]:
            merged_pages.append(o_idx[k])
        elif in_b and o_idx[k] == b_idx[k]:
            merged_pages.append(t_idx[k])
        elif in_b and t_idx[k] == b_idx[k]:
            merged_pages.append(o_idx[k])
        else:
            sys.exit(1)
    elif in_o:
        if in_b and not in_t:
            sys.exit(1)
        merged_pages.append(o_idx[k])
    else:
        if in_b and not in_o:
            sys.exit(1)
        merged_pages.append(t_idx[k])
out_doc = dict(ours)
out_doc["pages"] = merged_pages
pathlib.Path(rel).write_text(json.dumps(out_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
MERGE_JSON_PAGES_PY
          git add -- "$f" || return 1
          continue ;;
        scripts/paid_placements/ledger.json|scripts/paid_placements/fix-queue.json|scripts/paid_placements/upsell-queue.json|scripts/paid_placements/profiles.json|scripts/paid_placements/split-balances.json|scripts/paid_placements/agreed-rescues.json|scripts/agency/packs.json|scripts/agency/upsells.json)
          need_queue_merge=1
          continue ;;
      esac
      need_regen=1
      git checkout --ours -- "$f" 2>/dev/null || git checkout --theirs -- "$f" 2>/dev/null || true
      echo "[deploy] regenerating conflicted generated file: $f" >&2
    done
    if [ -n "$need_queue_merge" ]; then
      python3 scripts/paid_placements/merge_queues.py --resolve-git-conflicts --repo . || return 1
    fi
    if [ -n "$need_regen" ]; then
      ran=" "
      for i in "${!REGEN_CMDS[@]}"; do
        case "$ran" in *" $i "*) continue ;; esac
        # Same command listed for several globs runs once.
        for j in "${!REGEN_CMDS[@]}"; do [ "${REGEN_CMDS[$j]}" = "${REGEN_CMDS[$i]}" ] && ran="$ran$j "; done
        bash -c "${REGEN_CMDS[$i]}" >&2 || { echo "[deploy] regen failed: ${REGEN_CMDS[$i]}" >&2; return 1; }
      done
      # Stage every generated output (incl. new files, e.g. a new sitemap-*.xml) so a
      # leftover unstaged diff never blocks `rebase --continue`.
      for i in "${!REGEN_GLOBS[@]}"; do
        git add -A -- ":(glob)${REGEN_GLOBS[$i]}" 2>/dev/null || true
      done
      # Drop any other tracked file a generator touched as a side effect (e.g. robots.txt):
      # mid-rebase the worktree holds no user edits (autoStash parked them), only regen output.
      git checkout -- . 2>/dev/null || true
    fi
    GIT_EDITOR=true git rebase --continue || true
  done
  return 0
}

# Fetch origin/main resiliently even inside partial/blobless or shallow cloud clones
# where git's connectivity walk can fail once on a missing promisor blob.
fetch_main() {
  git fetch origin main && return 0
  echo "[deploy] WARN: plain 'git fetch origin main' failed; retrying with --refetch / --unshallow..." >&2
  git -c fetch.fsckObjects=false -c transfer.fsckObjects=false -c fetch.negotiationAlgorithm=noop fetch --no-auto-gc --refetch origin main && return 0
  git -c fetch.fsckObjects=false fetch --filter=blob:none origin main && return 0
  git fetch --unshallow origin main && return 0
  return 1
}

# Remove untracked content-addressed review evidence files ONLY when target_ref
# already tracks the exact same path with the exact same Git blob OID (concurrent
# runs freezing the same shared policy/source artifact). Never touch differing files.
clean_identical_evidence_collisions() {
  python3 - "${1:-origin/main}" <<'PY' 2>/dev/null || true
import os, subprocess, sys
target = sys.argv[1]
if subprocess.run(['git', 'rev-parse', '--verify', '-q', target], capture_output=True).returncode != 0:
    sys.exit(0)
untracked = subprocess.check_output(
    ['git', 'ls-files', '--others', '--exclude-standard', '-z', '--', 'reports/content-review-evidence']
).split(b'\0')
for raw in untracked:
    if not raw:
        continue
    rel = os.fsdecode(raw)
    if os.path.islink(rel) or not os.path.isfile(rel):
        continue
    r = subprocess.run(['git', 'rev-parse', '--verify', '-q', f'{target}:{rel}'], capture_output=True, text=True)
    if r.returncode != 0 or not r.stdout.strip():
        continue
    l = subprocess.run(['git', 'hash-object', '--', rel], capture_output=True, text=True)
    if l.returncode == 0 and l.stdout.strip() == r.stdout.strip():
        os.unlink(rel)
PY
}

# Run `git rebase <args>`; on conflict try resolve_generated, else abort. 0 = landed.
rebase_or_regen() {
  local autostash=true
  [ "${LAND_PRESERVE_WORKTREE:-}" != "1" ] || autostash=false
  if [ "${LAND_PRESERVE_WORKTREE:-}" = "1" ] &&
     { ! git diff --quiet || ! git diff --cached --quiet; }; then
    echo '[deploy] main moved while unrelated working changes are present; preserve them without autostash and reconcile the publication branch.' >&2
    return 1
  fi
  clean_identical_evidence_collisions origin/main
  if git -c "rebase.autoStash=$autostash" rebase "$@"; then return 0; fi
  # A refused rebase never created a conflict state; do not report it as resolved.
  if [ ! -d "$(git rev-parse --git-path rebase-merge)" ] && [ ! -d "$(git rev-parse --git-path rebase-apply)" ]; then return 1; fi
  if resolve_generated; then return 0; fi
  git rebase --abort 2>/dev/null || true
  return 1
}

# PRE-PUSH PRECHECK — a repo-specific gate run on the merged tree right before every push.
# If .claude/scripts/deploy-precheck.sh exists it gets the files this run changed vs
# origin/main as args; non-zero = nothing is pushed (exit 4). Catches a data-file break
# BEFORE it reaches main, where it would fail every build for every routine (2026-10-12
# layer3labs: a merged-entry duplicate-key break blocked all deploys 05:05-12:08 UTC).
PRECHECK="$(git rev-parse --show-toplevel 2>/dev/null || pwd)/.claude/scripts/deploy-precheck.sh"
run_precheck() {
  if [ -f ".claude/content-review-policy.json" ] && [ -f ".claude/tools/final-reviewed-source.py" ]; then
    python3 .claude/tools/final-reviewed-source.py "$run_base" || return 1
  fi
  [ -f "$PRECHECK" ] || return 0
  local changed
  changed="$(git diff --name-only --diff-filter=ACMR origin/main HEAD)"
  [ -n "$changed" ] || return 0
  # shellcheck disable=SC2086
  # Keep the gate isolated without an exec argv limit for large evidence closures.
  # The same complete changed-file list remains available as positional arguments.
  (
    set -- $changed
    source "$PRECHECK"
  )
}

case "$cmd" in
  mark)
    # Record the tip we inherited. Everything committed after this is THIS run's work.
    if [ -s "$base_file" ]; then
      if git merge-base --is-ancestor "$(cat "$base_file")" HEAD; then
        echo "[deploy] retaining original RUN_BASE for '$branch' = $(cat "$base_file")"
        exit 0
      fi
      echo '[deploy] existing RUN_BASE is unrelated; preserve it and report the failed dependency.' >&2
      exit 3
    fi
    git rev-parse HEAD > "$base_file"
    echo "[deploy] pinned RUN_BASE for '$branch' = $(cat "$base_file")"
    ;;

  push)
    if [ -f "$base_file" ]; then
      run_base="$(cat "$base_file")"
    else
      # Fallback when the caller never marked: use the merge-base with main. This is exactly
      # correct for a cleanly-forked branch. It is NOT sufficient to strip foreign commits on
      # a shared branch (that is what `mark` is for) — so warn loudly.
      fetch_main >/dev/null 2>&1 || { echo '[deploy] current main unavailable; NOT pushed.' >&2; exit 3; }
      run_base="$(git merge-base HEAD origin/main 2>/dev/null || true)"
      echo "[deploy] WARN: no RUN_BASE mark found; falling back to merge-base ${run_base:-<none>}." >&2
      echo "[deploy] WARN: call 'deploy-run-to-main.sh mark' at run start to guarantee only this run ships." >&2
    fi

    if [ -z "${run_base:-}" ]; then
      echo "[deploy] ERROR: could not determine a base commit." >&2
      exit 3
    fi

    fetch_main || { echo '[deploy] current main unavailable; NOT pushed.' >&2; exit 3; }
    if ! git merge-base --is-ancestor "$run_base" HEAD; then
      echo '[deploy] recorded run base is not an ancestor of this run; NOT pushed.' >&2
      exit 3
    fi

    # Isolate this run's commits onto the latest main. A conflict here is a genuine
    # overlap with concurrent work -> abort and preserve it for the caller's existing
    # correction/review or automatic failure-report path.
    # rebase.autoStash: a routine's working tree is often still dirty at deploy time
    # (generated ledgers, rebuilt dist/, lockfiles the run never staged). Without this,
    # git refuses with "cannot rebase: You have unstaged changes" and the whole run is
    # thrown away as a phantom "conflict". Autostash parks those files, replays our
    # commits, then restores them.
    # Rebase the BRANCH, not a literal HEAD: `rebase --onto X base HEAD` leaves the repo on
    # a DETACHED HEAD, so the local branch never moves and the next run's per-branch state
    # key collapses to "HEAD" (ported from the_bot_scout).
    if [ "$branch" != "HEAD" ]; then rebase_target="$branch"; else rebase_target="HEAD"; fi
    # When the marked base is already on main, all inherited history is published.
    # A normal rebase excludes main commits merged DURING the run. --onto with the
    # older mark would replay that published history and manufacture conflicts.
    # If the mark contains unpublished foreign history, retain --onto isolation.
    rebase_args=(--onto origin/main "$run_base" "$rebase_target")
    if git merge-base --is-ancestor "$run_base" origin/main; then
      rebase_args=(origin/main "$rebase_target")
      echo '[deploy] inherited run base is published; replaying only commits absent from current main.'
    fi
    # Conflicts confined to .claude/scripts/deploy-regenerable.txt files are rebuilt automatically.
    for pending_state in rebase-merge rebase-apply MERGE_HEAD CHERRY_PICK_HEAD REVERT_HEAD; do
      if [ -e "$(git rev-parse --git-path "$pending_state")" ]; then
        echo "[deploy] unfinished Git operation ($pending_state); preserve it and reconcile before publication." >&2
        exit 3
      fi
    done
    if git merge-base --is-ancestor "$run_base" origin/main &&
       git merge-base --is-ancestor origin/main HEAD; then
      echo '[deploy] current main is already included; no rebase or autostash needed.'
    elif ! rebase_or_regen "${rebase_args[@]}"; then
      echo "[deploy] CONFLICT: could not replay this run's commits onto latest main (see git error above)." >&2
      exit 3
    fi
    # HEAD is now: latest-origin/main + only-this-run's-commits.

    # Push, retrying if the base moves again under us. After the initial --onto, every
    # commit below our run's commits is already on the remote, so a plain rebase now
    # replays ONLY our commits — it can never re-introduce foreign work.
    for attempt in 1 2 3; do
      if [ -n "${PUBLISHER_RELEASE_DIR:-}" ]; then
        python3 -m scripts.publisher_failover.worker --restage "$PUBLISHER_RELEASE_DIR" || {
          echo '[deploy] Publisher ownership or exact reviewed content changed; NOT pushed.' >&2
          exit 4
        }
      fi
      if ! run_precheck; then
        echo "[deploy] PRECHECK FAILED: this run's changes would break the build; NOT pushed (see errors above)." >&2
        exit 4
      fi
      # Flask sites importing scripts.generate_seo_pages at runtime need a src/ change
      # when a run only edited scripts/*.py, so Render service Build Filters never skip deploy.
      if [ -f "server.py" ] && grep -q 'scripts\.generate_seo_pages' server.py 2>/dev/null; then
        run_delta="$(git diff --name-only origin/main...HEAD 2>/dev/null || true)"
        if printf '%s\n' "$run_delta" | grep -Eq '^scripts/.*\.py$' &&
           ! printf '%s\n' "$run_delta" | grep -Eq '^(src/|templates/|static/|server\.py$)'; then
          mkdir -p src
          printf '# Auto-updated by deploy-run-to-main.sh so Render rebuilds runtime scripts/*.py changes.\nCONTENT_SOURCE_REV = "%s"\n' "$(git rev-parse HEAD)" > src/_render_deploy_stamp.py
          git add -- src/_render_deploy_stamp.py
          git commit --only -qm "Trigger Render runtime rebuild for scripts/*.py content update" -- src/_render_deploy_stamp.py || true
        fi
      fi
      # A primary publisher can finish a long build after its lease expires.
      # Bind its exact committed blobs only after precheck, immediately before
      # every push; trusted main verifies the same native fence again in CI.
      if [ -z "${PUBLISHER_RELEASE_DIR:-}" ] && [ -f scripts/publisher_failover/primary_release.py ]; then
        python3 -m scripts.publisher_failover.primary_release || {
          echo '[deploy] Primary publisher ownership expired or changed; NOT pushed.' >&2
          exit 4
        }
      fi
      use_land_workflow=false
      if [ "$target" = "land" ]; then
        if [ "${LAND_PREFER_DIRECT:-0}" != "1" ] || [ "${GITHUB_ACTIONS:-}" = "true" ] || [ -n "${PUBLISHER_RELEASE_DIR:-}" ] ||
           git diff --name-only origin/main...HEAD 2>/dev/null | grep -Eq '^reports/paid-placements/publisher-(primary|backup)/.*/release\.json$'; then
          use_land_workflow=true
        elif git push origin HEAD:main; then
          echo "[deploy] pushed $(git rev-parse --short HEAD) directly to main (attempt ${attempt})."
          case "$branch" in
            claude/*)
              git fetch -q origin "$branch" 2>/dev/null || true
              git push --force-with-lease --set-upstream origin "HEAD:refs/heads/$branch" 2>/dev/null \
                || git push --set-upstream origin "HEAD:refs/heads/$branch" 2>/dev/null \
                || echo "[deploy] WARN: main updated, but could not mirror refs/heads/$branch." >&2
              ;;
          esac
          rm -f "$base_file"
          if [ "$(git rev-parse --abbrev-ref HEAD)" = "HEAD" ]; then
            git checkout -B main >/dev/null 2>&1 \
              && echo "[deploy] reattached to main at $(git rev-parse --short HEAD)." \
              || echo "[deploy] WARN: still detached; run 'git checkout -B main' by hand." >&2
          fi
          exit 0
        else
          git fetch -q origin main 2>/dev/null || true
          if git merge-base --is-ancestor origin/main HEAD 2>/dev/null; then
            echo "[deploy] direct push to main refused while base is current; falling back to claude/land/* workflow." >&2
            use_land_workflow=true
          else
            echo "[deploy] push rejected (base moved); rebasing + retrying (${attempt}/3)." >&2
            if ! rebase_or_regen origin/main; then
              echo "[deploy] CONFLICT on retry rebase; aborting." >&2
              exit 3
            fi
            continue
          fi
        fi
      fi
      if [ "$use_land_workflow" = "true" ]; then
        land_branch="claude/land/${key}-$(date +%s)"
        if ! git push origin "HEAD:refs/heads/${land_branch}"; then
          echo "[deploy] FAILED: could not push ${land_branch}." >&2
          exit 3
        fi
        head_sha="$(git rev-parse HEAD)"
        # GITHUB_TOKEN pushes cannot start another push workflow. Dispatch the SAME
        # reviewed landing workflow explicitly; do not bypass it or push main directly.
        if [ "${GITHUB_ACTIONS:-}" = "true" ]; then
          landing_priority=normal
          [ -z "${PUBLISHER_RELEASE_DIR:-}" ] || landing_priority=paid-publisher
          if ! gh workflow run land.yml --ref main -f "branch=${land_branch}" -f "priority=${landing_priority}"; then
            echo "[deploy] landing dispatch failed; branch preserved, not landed." >&2
            exit 5
          fi
        fi
        echo "[deploy] pushed $(git rev-parse --short "$head_sha") to ${land_branch}; waiting for the land workflow to merge it into main."
        rm -f "$base_file"
        land_deadline=$(( $(date +%s) + ${LAND_DEADLINE:-600} ))
        while :; do
          git fetch -q origin main 2>/dev/null || true
          if git merge-base --is-ancestor "$head_sha" origin/main 2>/dev/null; then
            case "$branch" in
              claude/*)
                git fetch -q origin "$branch" 2>/dev/null || true
                git push --force-with-lease --set-upstream origin "origin/main:refs/heads/$branch" 2>/dev/null \
                  || git push --set-upstream origin "origin/main:refs/heads/$branch" 2>/dev/null || true
                ;;
            esac
            echo "[deploy] landed: origin/main ($(git rev-parse --short origin/main)) now contains $(git rev-parse --short "$head_sha")."
            exit 0
          fi
          # Read-only check of THIS attempt's own land run (bound by its unique title and sha). A verified
          # terminal failure (e.g. a billing block that never starts the job) stops the wait now instead of
          # polling to the deadline. Unknown, pending or unrelated runs never stop it; nothing is retried,
          # re-dispatched or pushed to main, and the branch stays on the remote.
          run_state="$(python3 "$(dirname "$0")/land-run-status.py" --branch "$land_branch" --sha "$head_sha" 2>/dev/null || true)"
          case "$run_state" in
            *'"state": "failed"'*)
              echo "[deploy] NOT LANDED: the land workflow run for ${land_branch} ended without merging: ${run_state}. Branch preserved on the remote; nothing was retried or pushed to main." >&2
              exit 5
              ;;
          esac
          if [ "$(date +%s)" -gt "$land_deadline" ]; then
            echo "[deploy] NOT LANDED after ${LAND_DEADLINE:-600}s: ${land_branch} is on the remote but the land workflow has not merged it (see the repo's Actions tab). Nothing is lost." >&2
            exit 5
          fi
          sleep "${LAND_POLL_SECONDS:-15}"
        done
      fi
      if git push origin HEAD:main; then
        echo "[deploy] pushed $(git rev-parse --short HEAD) to main (attempt ${attempt})."
        # Mirror this invocation's owned cloud branch at the same published commit.
        # Claude's native completion check then sees the branch as fully pushed even after rebase.
        case "$branch" in
          claude/*)
            git fetch -q origin "$branch" 2>/dev/null || true
            git push --force-with-lease --set-upstream origin "HEAD:refs/heads/$branch" 2>/dev/null \
              || git push --set-upstream origin "HEAD:refs/heads/$branch" 2>/dev/null \
              || echo "[deploy] WARN: main updated, but could not mirror refs/heads/$branch." >&2
            ;;
        esac
        rm -f "$base_file"
        # Never leave the checkout detached: the next run must start on a real branch.
        if [ "$(git rev-parse --abbrev-ref HEAD)" = "HEAD" ]; then
          git checkout -B main >/dev/null 2>&1 \
            && echo "[deploy] reattached to main at $(git rev-parse --short HEAD)." \
            || echo "[deploy] WARN: still detached; run 'git checkout -B main' by hand." >&2
        fi
        exit 0
      fi
      echo "[deploy] push rejected (base moved); rebasing + retrying (${attempt}/3)." >&2
      fetch_main || { echo '[deploy] retry could not refresh main; NOT pushed.' >&2; exit 3; }
      if git merge-base --is-ancestor origin/main HEAD 2>/dev/null && [ -f .github/workflows/land.yml ]; then
        echo "[deploy] direct push to main refused while base is current; falling back to claude/land/* workflow." >&2
        target="land"
        LAND_PREFER_DIRECT="0"
        continue
      fi
      if ! rebase_or_regen origin/main; then
        echo "[deploy] CONFLICT on retry rebase; aborting." >&2
        exit 3
      fi
    done

    echo "[deploy] FAILED: base kept moving; could not land on main after 3 attempts." >&2
    exit 3
    ;;

  verify)
    # verify URL[=needle]...  — poll (up to VERIFY_DEADLINE s, default 420) until every URL
    # is 200 AND, when a needle is given, its body contains that text. The needle is what
    # makes this meaningful for an ENRICHED page: an existing page is 200 long before the
    # new deploy lands, so "200" alone proves nothing there — pass URL=NewVendorName.
    shift
    [ $# -eq 0 ] && { echo "usage: deploy-run-to-main.sh verify URL[=needle]..." >&2; exit 2; }
    start=$(date +%s)
    v_deadline=${VERIFY_DEADLINE:-720}
    deadline=$(( start + v_deadline ))
    nudge_delay=${VERIFY_NUDGE_AT:-$(( v_deadline >= 840 ? v_deadline / 2 : (v_deadline > 420 ? 420 : v_deadline / 2) ))}
    nudge_at=$(( start + nudge_delay ))
    nudged=""
    pending=("$@")
    # HOST CHECK — with RENDER_API_KEY, ask the host what it did with main every ~30s. A FAILED
    # build ends the wait at once with its log (exit 6 gate / 7 infra after one retry) instead of
    # polling a 404 for the whole deadline and then nudging a tree that cannot build.
    HOSTCHK="$(dirname "$0")/render-deploy-status.sh"
    host_last=0; host_retried=""; host_status=""; host_commit=""
    host_check() {
      [ -n "${RENDER_API_KEY:-}" ] && [ -x "$HOSTCHK" ] || return 0
      [ $(( $(date +%s) - host_last )) -ge 30 ] || return 0
      host_last=$(date +%s)
      local out rc
      out="$("$HOSTCHK" status 2>&1)"; rc=$?
      host_status="$(printf '%s' "$out" | sed -n '1s/.*STATUS=\([^ ]*\).*/\1/p')"
      host_commit="$(printf '%s' "$out" | sed -n '1s/.*COMMIT=\([^ ]*\).*/\1/p')"
      case $rc in
        6) echo "[verify] HOST BUILD FAILED on a build gate; the page cannot go live until it is fixed:" >&2
           printf '%s\n' "$out" >&2
           exit 6 ;;
        7) if [ -z "$host_retried" ]; then
             host_retried=1
             echo "[verify] host build failed on infrastructure; asking for a fresh build." >&2
             "$HOSTCHK" retry >&2 || true
             deadline=$(( deadline + ${VERIFY_NUDGE_EXTRA:-300} ))
           else
             echo "[verify] host build failed on infrastructure twice:" >&2
             printf '%s\n' "$out" >&2
             exit 7
           fi ;;
      esac
      return 0
    }
    while [ ${#pending[@]} -gt 0 ]; do
      host_check
      still=()
      for spec in "${pending[@]}"; do
        u="${spec%%=*}"; needle=""; [ "$spec" != "$u" ] && needle="${spec#*=}"
        # Cache-bust: the CDN caches a 404 for minutes after the page goes live (s-maxage=300),
        # so without a unique query the poll can keep seeing the stale miss past the deadline.
        case "$u" in *\?*) bust="${u}&v=$(date +%s)" ;; *) bust="${u}?v=$(date +%s)" ;; esac
        body="$(curl -sL --max-time 20 -w '\n%{http_code}' "$bust" || echo 000)"
        code="${body##*$'\n'}"
        if [ "$code" = "200" ] && { [ -z "$needle" ] || printf '%s' "$body" | grep -qF -- "$needle"; }; then
          echo "200 $u${needle:+ (contains: $needle)}"
        else
          still+=("$spec")
        fi
      done
      pending=("${still[@]+"${still[@]}"}")
      [ ${#pending[@]} -eq 0 ] && { echo "[verify] all URLs live (200${1:+, content present})"; exit 0; }
      if [ "$(date +%s)" -ge "$deadline" ]; then
        for spec in "${pending[@]}"; do u="${spec%%=*}"; echo "FAIL $(curl -sL -o /dev/null -w '%{http_code}' --max-time 20 "$u" || echo 000) $spec"; done
        echo "[verify] deadline passed with ${#pending[@]} URL(s) not live" >&2; exit 1
      fi
      # NUDGE — still not live halfway through: push ONE empty commit to main so the host
      # starts a fresh build. A Render build can die before it starts (2026-10-12 ec60750:
      # "could not read Username for 'https://github.com'" on clone, a transient GitHub-auth
      # blip) and Render never retries it, so the change sits unpublished until some other
      # routine happens to push. The empty commit is built on origin/main's tree, so it never
      # touches the working tree or ships anything new. VERIFY_NUDGE=0 turns it off.
      # With the host check available, nudge only when the host never saw the push (its latest
      # deploy is live for an older commit); a build in progress just needs more time.
      case "$host_status" in
        build_in_progress|update_in_progress|pre_deploy_in_progress|created|queued) nudge_ok="" ;;
        live) git fetch -q origin main 2>/dev/null || true
              [ "$host_commit" != "$(git rev-parse --short=7 origin/main 2>/dev/null)" ] && nudge_ok=1 || nudge_ok="" ;;
        *) nudge_ok=1 ;;
      esac
      if [ -z "$nudged" ] && [ -n "$nudge_ok" ] && [ "${VERIFY_NUDGE:-1}" != "0" ] && [ "$(date +%s)" -ge "$nudge_at" ]; then
        nudged=1
        for _ in 1 2 3; do
          git fetch -q origin main || continue
          nudge_tree='origin/main^{tree}'
          nudge_stamp='.render-deploy-stamp'
          git cat-file -e 'origin/main:server.py' 2>/dev/null && nudge_stamp='src/_render_deploy_stamp.py'
          nudge_idx="$(mktemp /tmp/l3-nudge-idx.XXXXXX)"
          rm -f "$nudge_idx"
          nudge_rev="$(git rev-parse origin/main)"
          nudge_blob="$(printf '# Auto-updated by deploy-run-to-main.sh verify nudge so Render bypasses Ignored Paths.\nCONTENT_SOURCE_REV = "%s"\nVERIFY_NUDGE_AT = %s\n' "$nudge_rev" "$(date +%s)" | git hash-object -w --stdin)" || { rm -f "$nudge_idx"; break; }
          if GIT_INDEX_FILE="$nudge_idx" git read-tree 'origin/main^{tree}' &&
             GIT_INDEX_FILE="$nudge_idx" git update-index --add --cacheinfo "100644,$nudge_blob,$nudge_stamp"; then
            nudge_tree="$(GIT_INDEX_FILE="$nudge_idx" git write-tree)" || { rm -f "$nudge_idx"; break; }
          fi
          rm -f "$nudge_idx"
          c="$(git commit-tree "$nudge_tree" -p origin/main -m "redeploy: not live after $(( $(date +%s) - start ))s; retrigger host build [skip-content]")" || break
          if git push -q origin "$c:main"; then
            echo "[verify] not live yet -> pushed redeploy commit $(git rev-parse --short "$c") to main" >&2
            deadline=$(( deadline + ${VERIFY_NUDGE_EXTRA:-300} ))
            break
          fi
        done
      fi
      sleep "${VERIFY_POLL_INTERVAL:-10}"
    done
    ;;

  *)
    echo "usage: deploy-run-to-main.sh {mark|push|land|verify URL[=needle]...}" >&2
    exit 2
    ;;
esac

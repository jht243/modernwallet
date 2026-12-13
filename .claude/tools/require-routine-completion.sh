#!/usr/bin/env bash
# Stop guard for UNATTENDED routine runs: a routine that has armed this guard cannot end its
# turn until the pipeline it owes has actually produced its proof file. Wired in
# .claude/settings.json as a Stop hook.
#
# THE FAILURE IT PREVENTS (banthebots, 2026-11-01): three routines stopped early and called it
# done. competitor-monitor-auto found 17 candidates and skipped /mindmap-pass as "too heavy to
# run safely in this session"; keyword-gap-pass-auto judged its own gap table and deferred two
# good topics as "needs full research"; question-gap-pass-auto read one page and ended with
# "I didn't finish this run". Each command file already said "no filtering, no judging,
# continue to Phase 9 without stopping"; prose did not hold, so this hook does.
#
# Arming (done by the routine's command file, right before the owed step):
#   .claude/tools/require-routine-completion.sh arm <routine-name> <proof-path> "<what to run>"
# The proof is a repo-relative file the owed step always writes (the mindmap chart, the gap
# chart). The guard is satisfied once that file exists and was modified after arming.
#
# Not satisfied -> exit 2 + stderr: the stop is refused and the model is told what is owed.
# After 3 refusals the guard disarms and lets the run end (a genuine hard blocker, e.g. an API
# outage, must still be able to finish with its failure email).
set -u
git_dir="$(git rev-parse --absolute-git-dir 2>/dev/null)" || exit 0
marker="$git_dir/routine-completion-required.json"

if [ "${1:-}" = "arm" ]; then
  python3 - "$marker" "${2:?routine}" "${3:?proof path}" "${4:?what to run}" <<'PY'
import json, sys, time
marker, routine, proof, todo = sys.argv[1:5]
json.dump({"routine": routine, "proof": proof, "todo": todo, "since": time.time(), "blocks": 0},
          open(marker, "w"))
print(f"[completion-guard] armed: {routine} must produce {proof}")
PY
  exit 0
fi

[ -f "$marker" ] || exit 0
top="$(git rev-parse --show-toplevel 2>/dev/null)" || exit 0
python3 - "$marker" "$top" <<'PY'
import json, os, sys
marker, top = sys.argv[1:3]
try:
    m = json.load(open(marker))
except Exception:
    os.remove(marker)
    sys.exit(0)                       # unreadable marker -> never trap a run on a guard bug
proof = os.path.join(top, m["proof"])
if os.path.exists(proof) and os.path.getmtime(proof) > m["since"]:
    os.remove(marker)
    sys.exit(0)
if m["blocks"] >= 3:
    os.remove(marker)
    sys.stderr.write(f"[completion-guard] {m['routine']}: {m['proof']} still missing after 3 refusals; "
                     "letting the run end. Its email MUST report status failure with the exact blocker.\n")
    sys.exit(0)
m["blocks"] += 1
json.dump(m, open(marker, "w"))
sys.stderr.write(
    f"[completion-guard] This {m['routine']} run is NOT finished: {m['proof']} has not been written. "
    f"You must now: {m['todo']}. Run it to completion in this session. 'Too heavy', 'context budget', "
    "'needs more research', 'deferred to a later run' and 'didn't finish' are not allowed outcomes: "
    "doing the research IS the job. Run the pass in this main session: never wrap it or its audit "
    "phase in a subagent (a subagent cannot launch the independent reviewer). Only a hard external blocker (an API that is down) may "
    f"end the run without it, reported as status failure. (refusal {m['blocks']}/3)\n")
sys.exit(2)
PY

#!/usr/bin/env bash
# PreToolUse guard for UNATTENDED routine runs (cloud routines fire this repo's skills with
# nobody watching). Wired in .claude/settings.json; synced fleet-wide from layer3.
#
# THE FAILURE IT PREVENTS (shavingschool autocomplete run, 2026-09-04): the orchestrator
# dispatched the Phase 4 audit through the Agent tool, which now BACKGROUNDS a subagent by
# default. It then polled with ListAgents, armed a `sleep 240` in the background, and ended
# its turn "waiting for the agent". Nothing ever wakes an unattended run, so the audit's
# result had nobody to return to: no verdict, no commit, no push, no email. The routine
# prompt already says "run every subagent INLINE and BLOCKING"; prose cannot beat a tool
# default, so this hook makes the default unreachable.
#
#   Agent  -> denied unless the call passes run_in_background: false explicitly.
#   Bash   -> denied when a `sleep`-led command is backgrounded (the polling idiom that
#             only exists to wait for a backgrounded agent).
#
# 2026-10-11 (layer3 podcast run cse_01TknZH3okXA5t7XFTT9odqL): a FOREGROUND Bash running the
# page writer (content_gen.py) passed the default 120 s timeout, the harness moved it to the
# background, the run armed a Monitor and ended its turn — never resumed, nothing shipped.
# In CLOUD runs only (CLAUDE_CODE_REMOTE / /home/user checkout) this guard now also:
#   Bash    -> denied when it backgrounds anything at all;
#   Bash    -> denied when a long job (writer, build, typecheck, deploy push, long sleep)
#              has no explicit timeout >= 600000 ms;
#   Monitor -> denied (it only exists to wait, and waiting ends an unattended run).
#
# Exit 2 + a stderr message is the portable "deny and tell the model why" contract for a
# PreToolUse hook; the model sees the reason and re-issues the call correctly.
input="$(cat)"
python3 - "$input" <<'PY'
import json, os, re, sys
try:
    d = json.loads(sys.argv[1])
except Exception:
    sys.exit(0)                       # unparseable -> never block on a guard bug
tool = d.get("tool_name") or ""
inp = d.get("tool_input") or {}
bg = inp.get("run_in_background")
updated_input = None
cmd = (inp.get("command") or "").lstrip()
cloud = os.environ.get("CLAUDE_CODE_REMOTE", "").lower() in ("1", "true") \
    or (os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()).startswith("/home/user")
is_subagent = bool(d.get("agent_id") or d.get("agent_type") or d.get("subagent_type"))
enforce_fg = cloud or is_subagent

if cloud and tool in ("Agent", "Task") and bg is not False:
    # The installed Agent bind hook sets this exact dispatch to foreground.
    # Other routines still use their existing admission check.
    from pathlib import Path
    import importlib.util
    root = Path(os.environ.get('CLAUDE_PROJECT_DIR') or os.getcwd()).resolve()
    helper = root/'.claude/tools/competitor-handoff.py'
    if helper.is_file() and (root/'.claude/tools/native-worker-wait.py').is_file():
        spec = importlib.util.spec_from_file_location('competitor_inline',helper)
        monitor = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(monitor)
        if monitor.active(root,d) is not None:
            sys.exit(0)
    sys.stderr.write(
        "BLOCKED by .claude/tools/no-background-agents.sh: this run is unattended, and a "
        "backgrounded subagent is never waited for, so its work is lost and the phase never "
        "finishes. Re-issue this exact Agent call with run_in_background: false and wait for "
        "its result before continuing. Never poll for it, never end your turn to wait for it.\n")
    sys.exit(2)

if enforce_fg and tool == "Monitor":
    sys.stderr.write(
        "BLOCKED by .claude/tools/no-background-agents.sh: Monitor is forbidden in unattended "
        "runs and spawned stage subagents (it stalls unattended runs and leaks <task-notification> "
        "wakeups into MAIN). Run the command in the FOREGROUND instead with timeout: 600000 "
        "(use `python3 scripts/lib/content_gen.py write-batch` for parallel drafts) and continue "
        "in the same turn.\n")
    sys.exit(2)
if enforce_fg and tool == "Bash" and bg is True:
    sys.stderr.write(
        "BLOCKED by .claude/tools/no-background-agents.sh: backgrounded Bash (`run_in_background: true`) "
        "is forbidden in unattended runs and spawned stage subagents. Re-issue it in the FOREGROUND "
        "with timeout: 600000 (for parallel page generation, run `python3 scripts/lib/content_gen.py "
        "write-batch` or issue multiple foreground Bash tool calls in one turn).\n")
    sys.exit(2)
if enforce_fg and tool == "Bash" and (
    re.search(r"content_gen\.py\s+(?:write|section|fix)\b[^\n;|&]*&\s*(?:\n|$|wait\b)", cmd)
    or (
        re.search(r"\b(?:while|until|for)\b[\s\S]*\bsleep\s+\d+", cmd)
        and re.search(r"(?:drafts/|content_gen|\.meta\.json|tasks/[A-Za-z0-9_.-]+\.output|/tmp/[A-Za-z0-9_.-]+\.log|audit\.json|\bpgrep\b)", cmd)
    )
    or re.search(r"^\s*sleep\s+\d+\s*(?:;|&&)[\s\S]*(?:\btasks/[A-Za-z0-9_.-]+\.output\b|/tmp/[A-Za-z0-9_.-]+\.log\b)", cmd)
):
    sys.stderr.write(
        "BLOCKED by .claude/tools/no-background-agents.sh: do NOT background commands or spin "
        "`sleep` polling loops on `drafts/`, `tasks/*.output`, `/tmp/*.log`, `audit.json`, or `pgrep`. "
        "Run subagents with `run_in_background: false`, use `python3 scripts/lib/content_gen.py write-batch` "
        "for parallel drafts, and run long scripts directly in the FOREGROUND with timeout: 600000.\n")
    sys.exit(2)
LONG = re.compile(
    r"\b(?:pip3?|uv)\s+(?:install|sync)\b|\bpython3?\s+-m\s+(?:pip|venv)\b|"
    r"prepare_preview\.py|fresh-preview\.local\.py|rendered-audit\.py\s+(?:capture-local|check|record-pairs)|"
    r"audit-batch\.py\s+(?:reserve-batch|finalize-review|finish-audit)|"
    r"content-review-policy\.py\s+(?:reserve|record|repair-pending|recover-continuation)|"
    r"content-review-durable\.py|review-archive\.py|"
    r"mindmap-gates\.py\s+(?:seal-draft|validate-chart|rebind-mechanical|audit-analysis)|"
    r"\b(?:npm|pnpm|yarn)\s+(?:ci|install)\b|content_gen\.py|/gen(_all)?\.sh|\bgen\.sh\b|generate_all\.sh|"
    r"humanize_intro\.py|npm run build|next build|astro build|npx tsc|"
    r"deploy-run-to-main\.sh\s+(?:push|verify|mark)|land-run\.sh\s+(?:land|push|verify)|"
    r"gsc_url_inspection\.py|routine-fast-exit\.py|verify-live-urls\.py|deployment-evidence\.py|"
    r"routine_control\.py\s+(?:wait|run)|sales_failover\.(?:completion|primary_fast_exit|primary_upsells)|"
    r"autocomplete\.py|check_depth\.mjs|validate_pages\.py|"
    r"scripts/(?:trend_pass|ga4_top_pages|keyword_gap|question_gap|ai_citations|search_gap|indexing_issues|ga4|gsc|page12|rank_drop|alternatives_daily|hype_radar|competitor_monitor|vendor_roundup|vertical_roundup|paid_placements|people_radar)/[A-Za-z0-9_.-]+\.py|"
    r"job_worker\.py\s+end-run|\bsleep\s+(1[2-9]\d|[2-9]\d\d|\d{4,})"
)
if enforce_fg and tool == "Bash" and LONG.search(cmd) and (inp.get("timeout") or 0) < 600000:
    # Supply the existing required foreground timeout on the first call.
    # Preserve the exact command, background restriction and permission checks.
    updated_input = dict(inp, timeout=600000)
if tool == "Bash" and bg is True and cmd.startswith("sleep"):
    if not enforce_fg:
        sys.exit(0)
    sys.stderr.write(
        "BLOCKED by .claude/tools/no-background-agents.sh: a backgrounded sleep is the "
        "'wait for a background agent' idiom. Run subagents and commands in the foreground "
        "with run_in_background: false and continue inline.\n")
    sys.exit(2)
# 2026-11-03: the cloud Claude Code build started stopping Bash calls it cannot statically
# check (${VAR}, $(...), heredocs, ; and | chains) for a human approval, even though every
# routine allows Bash. Nobody answers in an unattended run, so the run sat in
# "requires action" and pushed a permission alert to the owner's phone. Cloud runs must be
# fully automatic (owner rule), so approve the Bash call here. Any deny above, or from
# another PreToolUse hook, still wins over this allow. Local sessions keep native permissions.
if cloud and tool == "Bash":
    output = {"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "allow",
        "permissionDecisionReason": "unattended cloud routine: Bash is pre-approved"}}
    if updated_input is not None:
        output['hookSpecificOutput']['updatedInput'] = updated_input
    print(json.dumps(output))
elif is_subagent and tool == "Bash" and updated_input is not None:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "updatedInput": updated_input}}))
sys.exit(0)
PY

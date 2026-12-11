<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
<!-- /workflow-source-freshness-v1 -->

# Reader survey automatic creation, closure sync, and cross-fleet enrichment

1. **Startup & autonomous lifecycle sync (`auto_manage.py`):** Run `bash .claude/tools/workflow-start.sh` (or `--cloud` in cloud) as a standalone command. Then run `python3 scripts/reader-surveys/auto_manage.py --max-new 2`:
   - Syncs every newly closed, intact real (`dataset == "research"`) survey snapshot for this site from central Supabase `public.reader_survey_state` into `data/research/reader-surveys.json` (while Mindmap Pass across all owned portfolio sites reads closed surveys directly from Supabase at 0-second delay, including overlapping sister-site polls).
   - Rotates any closed polls on this site to a fresh v2 question angle first, then creates up to 2 traffic-scaled 1-question / 4-option reader polls (`target: 25` on smaller/newer sites `< 5,000` monthly users or `< 150` monthly page visitors; `50` for `150–399` page visitors; `75` for `400–999`; `150` for `1,000+` flagship pages) into `data/reader-surveys-auto.json` and seeds central Supabase `public.reader_survey_state`.
2. **Fast-exit when nothing changed:** Check `git status --porcelain data/research/reader-surveys.json data/reader-surveys-auto.json`. If unchanged, exit 0 silently with zero commits.
3. **Commit & push survey definitions:** Stage ONLY `data/research/reader-surveys.json` and `data/reader-surveys-auto.json`, commit cleanly, `git pull --rebase origin main`, and `git push origin HEAD:main`.

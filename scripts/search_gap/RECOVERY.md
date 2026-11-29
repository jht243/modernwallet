# Search Gap Edge-Case & Resumed-Job Recovery Playbooks (2026-11-28)

Read this file **ONLY** when:
- `resumed == true` on `start-and-list` / `list-gaps`
- `job_worker.py finish` fails validation
- Running on DB-backed Lawfare (`preview.py lawfare`), Next.js Google-font drift (`fonts.py`), or Python WSGI local apps (`prepare_preview.py`)
- Executing an owner-authorized `park` or `owner-close`

Fresh normal runs with `resumed == false` do **not** need this file.

## Search-only separate preview repairs

These helpers run only inside `search-gap-content-auto` and do not alter production configuration, shared comparison rules, or other routines.

**Lawfare / Rank & Pay:** For a DB-backed Lawfare candidate, run `python3 scripts/search_gap/preview.py lawfare --out reports/search-gap/<job>/preview-<attempt> --port <free port>` from the candidate repository. Existing central Supabase service credentials suffice. The service-only broker returns public published rows and genuine OG signatures; it never distributes the production database password, admin token, or Render key. The helper starts the actual candidate app against an isolated SQLite fixture with a hashed method receipt. If the candidate changes public rows, use a separately reviewed JSON `--candidate-patch` for the isolated fixture only. Never mutate production data to build a preview. The local candidate must include the actual candidate source. Review the full rendered candidate independently, then use unchanged `rendered-audit.py` `check`/`compare` and `finish`. Keep the owned preview running until `finish`'s recapture; stop it afterward. For cached servers such as Rank & Pay, restart the owned candidate preview after final changes, use the normal scoped production deployment, and wait for the new live render; a pre-change process cache does not prove the candidate failed.

**Next Google font drift:** When independent preview builds differ because Google CSS changed, run `python3 scripts/search_gap/fonts.py --base-url <canonical URL> --out reports/search-gap/<job>/fonts-<attempt> --google-url <actual next/font Google CSS URL> ...`. Find a Prayer's Fraunces/Inter URLs are the default when none is supplied. This fetches genuine deployed stylesheet/font bytes and Google inputs; only identical WOFF2 bytes/family/style/weight permit the observed unicode endpoint pin. Different assets/partitions fail for real reconciliation. Use only the returned `buildEnvironment` on the separate actual candidate build. This uses Next's external-input fixture interface, honestly recorded in `font-method.json`; it is not a fresh unmodified Google response or a Render build. Preserve/checkpoint source URLs, actual asset hashes, original/pinned inputs, and method receipt; rehydrate paths with `--restore` only for the same canonical URL. Independently review the entire resulting rendered candidate (including actual fonts at narrow/wide widths), then unchanged native exact live comparison. Do not patch HTML, snapshots, fingerprints, the comparator, or production fonts. A method receipt alone is not a review PASS.

**Python native apps:** Run `python3 scripts/search_gap/prepare_preview.py` once with a `600000` ms foreground tool timeout, then use its returned interpreter for the actual local app and render capture. It creates a private virtual environment, installs the real requirements, and checks the native server import with real exit statuses. Never install into the cloud system Python, pipe install/import errors through `tail`/`echo`, or wait with `pgrep` loops that match their own command text. Keep the native preview server owned and alive until `finish` recaptures it.

**Server-rendered HTTP HTML capture:** Capture with `--manifest`, `--base-url`, and `--out` only (`--dom-dir` is hydrated-browser-DOM input, not an output directory).

**Metadata-only proofs:** Search findability can resolve a term by changing already-approved index metadata without changing its destination article. A retained completion may carry `metadataOnly` proofs with `paths`, the original approval manifest, actual independent metadata `auditReceipt`, `approvedValues`, `sourceCommit`, `actionId`, `sourceFile`, and `assignment`. Archive already-approved metadata source via `python3 .claude/tools/review-archive.py metadata --intake ORIGINAL --completion RECEIPT` (recover after a reset via `python3 .claude/tools/review-archive.py restore --job ORIGINAL_INTAKE_RUN_ID`). Article body edits still require full rendered approvals.

## Automatic reconciliation of an already-published historical job

If a resumed job has content already published on `main` and its original approved snapshot was honestly captured from production, retain that snapshot and its actual independent review unchanged. Before another reviewer or fresh discovery, restore the saved source/receipts and run the existing native app separately on loopback. Capture the complete original manifest from that separate build. If its exact fingerprints differ, use the existing targeted correction and retained review budget. Never invent a missing prepublication preview or reset the job.

When the independently built output exactly matches the original reviewed output, add `rendered.postPublicationRecovery` to a new completion version with `method: "retrospective-exact-render"`, `originalApprovedSha256` (the actual original approved file SHA-256), `publishedCommit` (the original full content commit already in `origin/main`, verified via `publication_history.py FULL_COMMIT`), and `preview` (the actual new loopback snapshot path). Leave `rendered.approved`/`review`/`live` and the approved decisions unchanged. `worker.py` validates the original approval and actual published history, recaptures that running independent preview, and performs the original full review/live checks before acknowledging the queue.

On a resumed job, inspect `recoverySummary.completionFile` before any `BUILD` or decision reviewer dispatch. Restore the earlier checkpoint artifacts, then use this exact retained completion and its genuine `chartReview` without repeating an already-completed disposition review. A `verifiedContinuation` on the current server job names still-outstanding production work and SHA-bound evidence; follow the identified corrective work before retrying `finish`.

## Parking a provably unfinishable job (owner rule 2026-11-13)

`park` is a last resort, used only after `list-gaps` has restored its checkpoints and `finish` has failed for a reason below:
```bash
python3 scripts/search_gap/job_worker.py park --site <site> --owner <runId> --intake <saved intake> --completion <retained reviewed completion> --reason "<specific cause>" [--holds <holds.json>]
```
Settled `no-addition`/`dropped` decisions and `published` decisions whose render groups validate are acknowledged normally. A `published` decision is parked only when its render group fails AND an exact SHA-bound evidence file referenced by that group's approved snapshot or review is absent from every recovery source. A `pending` decision is parked only with a verified hold in `--holds` (`released-at-audit-limit` or `unreviewable-noindex`). Parked observations stay unresolved with an honest `resolution.parked` record.

## Owner close-out & manual 4-step `owner-close --auto` fallback

When an owner-registered `reports/search-gap/owner-requests/<runId>.json` exists in `search_gap_owner_requests`, run `job_worker.py owner-close ... --check`, publish verified `publish-as-written` drafts, and run `owner-close --site <site> --owner <runId> --intake <intake> --request <request> [--published <json> --published-commit <commit>]`.

When `search_gap_owner_policy.auto_close` is enabled, prefer single-command `job_worker.py end-run --deploy`. Its manual 4-step equivalent is:
1. Optional `reports/search-gap/auto-close-written.json`: `{candidateId: [{path, requiredText}]}` (`20+` chars from the reviewed page text; `end-run` / `owner-close --auto` also auto-discovers passing reviewed drafts from `.claude/content-review/state.json`).
2. `python3 scripts/search_gap/job_worker.py owner-close --auto [--written <file>] --site <site> --owner <runId> --intake <intake> --check`.
3. Revert any unreviewed/held sibling edits, deploy verified `publish-as-written` drafts, and confirm live HTTP 200.
4. Run `owner-close --auto` without `--check`, adding `--published <json {candidateId: [paths]}>` and `--published-commit <commit>`.

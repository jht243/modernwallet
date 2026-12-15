
<!-- fleet-author-defaults-v1 -->
**Author defaults — owner instruction, 2026-10-29:** Apply `_content-standard.md`, “Existing site author by default; missing person never holds publication,” ahead of older generic named-reviewer rules. Reuse this site's established default/category author automatically. If no person exists, use the existing publisher/editorial identity or omit an optional personal byline; a person can be added later. Do not ask for an author/professional assignment, block preparation or publication, or fabricate credentials/review dates. The independent Phase 4 reviewer is an automatic agent; internal `author`/`reviewer` actor IDs remain distinct and are separate from the public byline. Keep source, safety/exclusion, rendered-page and live-verification checks.
<!-- /fleet-author-defaults-v1 -->


<!-- mindmap-unattended-publication-v1 -->
**Unattended Mindmap authorization and recovery:** Apply `_mindmap-execution.md`, “Authorized unattended Mindmap: continue through publication,” before the default Phase 0/stop rules below. Explicitly authorized end-to-end routines record their existing authorization, save the complete independently reviewed chart and continue through publication without asking. Use the single shared per-page audit budget. Once all allowed audits are exhausted, automatically publish the exact final audited snapshot with non-liability FAIL findings preserved (never editing an exhausted route post-audit or asking how held pages should go out), isolating ONLY a narrow direct legal/physical-harm `liabilityBlock` (e.g. incorrect medical dosing; never general medical pricing, clinic locations, attribution phrasing, `scopeAndExclusions`, or SEO/style findings), explicit `professionalReviewRequired: true`, explicit client holds, or mechanical deployment failures. Manual runs retain their Phase 0 approval gate. A generated `ready-for-approval` chart is accepted after structural validation plus the separately recorded authorization; never rewrite it merely to change status.
<!-- /mindmap-unattended-publication-v1 -->


<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`. Local isolated checkouts must include current uncommitted/unpushed source instructions, code, configuration and dependencies; cloud checkouts must match the live published default branch, not a cached remote reference. Cloud cannot see unpublished laptop files: ship reviewed workflow changes before expecting cloud to use them. Missing helpers, failed verification or stale inputs block the affected repository; resolve/integrate the listed dependencies while preserving unrelated work, then recheck. Never bulk-copy dirty files, bypass the check, invent a passing receipt or publish inherited changes without their required review. The check permits this run's own edits after a verified start. Preserve all existing scope, exclusions, schedules, approvals and publication rules. Non-repository tasks have no checkout to check. No new human approval gate.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
Startup returns a fresh `runId` after verification; pass it via `--run-id` to this run's later startup checks and every `workflow-preflight.py prepare`. Never reuse an old run ID for a new routine, including in the same chat. A runner may instead supply a fresh per-invocation `WORKFLOW_RUN_ID` consistently.
<!-- /workflow-source-freshness-v1 -->

# Phase 9 — Commit + deliver

<!-- mindmap-visible-checks-v1 -->
**Approval chart: completed preparation only.** Follow `_workflow-checkpoints.md`, “Approval chart — completed preparation only.” Finish applicable instruction reading, primary-source research, duplicate review, testing/evidence decisions, and takeaway briefs BEFORE showing the chart. Show one **Preparation check** row: `✅ Passed` linking readiness evidence (or `❌ Failed` with specific failures blocking approval). Keep Phases 1–9 as future execution; never show pending cells. Unattended `*-auto` callers — AND manual `/mindmap-pass` runs on AI `modelLaunch` briefs (`docs/model-launch-page-family.md`, where the launch page family is deterministic) OR briefs backed by a concrete vendor announcement/blog/release URL or named product/feature/agent launch — build and independently review `preparationMode: "full"` (`## New-page briefs` + link inspections) upfront before Phase 0 (running Round-2 `CHART-REVIEW` when Round 1 flags math, duplicate, source, or scope defects) so human approval goes straight to `WRITE` with zero post-Phase-0 double-review. General open-ended manual `/mindmap-pass` runs without a concrete release URL or named product launch use `preparationMode: "fast-scope"` (`## Scope briefs` inline in saved and displayed charts) before the Phase 0 human gate, then expand `preparationMode: "full"` for approved rows right after approval before Phase 3 writing. Approval remains the sole human gate.
<!-- /mindmap-visible-checks-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->


<!-- chart-obligation: p9-publication-and-live-scope -->
**Testing & live publication preparation:** Disclose explicit planned commit, default-branch land/push (or explicit local-only scope), host-provenance verification (`deployment-evidence.local.py` on Layer3 or `deployment-evidence.py` on fleet), exact `rendered-audit.py` live comparison across all affected and shared-template routes, `_testing-labels.md` adapter validation (blocking mismatched or unsupported leftover testing claims), and post-live canonical HTTP-200 IndexNow submission.
<!-- /chart-obligation -->

**Testing publication check:** Apply `_testing-labels.md` to every affected route. Verify its exact-content evidence decision and built title, metadata, byline, methods and schema with the active site's adapter. If a shared rendering change affects other routes, include them in validation. Missing/stale approval, mismatched labels or unsupported leftover testing claims block publication of the affected content. Missing adapters must be wired and verified before tested labels can be enabled; do not create permission or fabricate records. Preserve local medical/psychedelic and other exclusions. This is a publication condition, not permission to rewrite unrelated historical pages.

<!-- fleet-evidence-contract-v2 -->
**Shared evidence and takeaway rules:** Read the active project's `.claude/commands/_decision-evidence.md` and `_testing-labels.md` before planning, writing, enriching, auditing or publishing substantive content. These contracts govern original analysis, honest visible attribution, intent-based takeaways and tested-label decisions, including work handed to mindmap by another routine. Apply them inside the existing Phase 3 / independent Phase 4 process; no separate workflow or extra human gate. Preserve site permissions, medical/psychedelic and all other exclusions, required professional review, existing sufficient verdicts and the no-addition branch. Local eligibility or an old TESTED template never proves a test happened. If this is a global routine, resolve its sibling shared contracts and install them in the active project before use while preserving local rules. These requirements supersede older blanket testing licenses, copied methods and automatic year/label instructions.
<!-- /fleet-evidence-contract-v2 -->

## Worker
After the informational Phase 8 summary, continue automatically within the publication scope authorized at Phase 0, provided every required independent review is complete with an actual PASS or configured final capped-FAIL release, and the exact rendered/non-editorial checks pass. Phase 8 adds no human approval gate:
1. Inspect the working tree and staging. Commit only this run’s independently approved changes — **always staging `reports/internal-proof-log.jsonl`, `<RUN_DIR>/prompts/*.pool-receipt.json` (when present), and this repository's reviewer-note store (`src/utils/reviewerNotes.ts`, `src/data/reviewer-notes.ts`, `lib/reviewer-notes.ts`, or `src/reviewer_notes.py` when updated for this run's routes) alongside the content and sitemap files so every published page's proof record and Publisher's Take reach `main`**. Preserve unrelated edits and pre-existing staged work, using a separate index or an isolated reviewed publication checkout when needed. Unexpected changes require attribution and reconciliation, never a blanket add, stash or reset.
2. Single commit:
   `Mindmap pass: {C} consolidations, {M} metadata, {N} new pages, {B} body, {L} link passes (chart: reports/mindmap-pass/<date>.md)`
   + blank line + short bullet list of routes touched + `Co-Authored-By: Claude Opus 4.8 <noreply@anthropic.com>`.
3. Deliver per the discovered push target: push directly to the default branch, or push a branch and open a PR.
4. Capture the actual publication commit SHA from the commit operation or isolated publication checkout. Fetch the intended remote branch and verify that this commit exists in its history and that the selected reviewed file blobs are unchanged. With a separate index or isolated publication checkout, the primary working checkout’s HEAD and pre-existing staging need not move. Record the publication SHA and remote proof.
5. Verify that the published commit contains only approved changes and that unrelated working files and pre-existing staging remain intact. Report the actual working-tree state; unrelated preserved work does not require cleanup.
6. **VERIFY THE EXACT REVIEWED OUTPUT LIVE — REQUIRED before IndexNow and the final report.** Follow `_rendered-page-audit.md` and use `rendered-audit.py` to capture every affected route after deployment, including routes affected by shared templates, injected copy, affiliate transformations and links. Confirm the reviewed source revision is deployed; HTTP 200 alone is not a PASS. Hydrate interactive content in a real browser, independently audit the complete final render, freshly recapture it and compare live output with the exact approved snapshot. Recheck changed output before claiming it shipped. Fix a failed route in place, rebuild, obtain the required affected-page review and verify again; editorial corrections use the single configured audit budget and its release rule; actual mechanical failures remain failures. If this run left a broken change live, restore its last verified version without reverting unrelated work. Keep the per-route status and exact comparison evidence in the final verification report. Do not proceed while required checks are unresolved.
On Layer3, host build evidence requires no API key: use `.claude/tools/deployment-evidence.local.py --expected-commit <actual-full-publication-sha> --out <new-internal-host-evidence.json>`. Its actual build-stamped host identity and repository ancestry are required; never substitute a manually written URL/200 evidence object. Reuse the existing exact live comparison.
7. **IndexNow submission, after exact live verification only.** Intersect the run’s IndexNow list with routes that returned HTTP 200, passed the exact reviewed-output comparison and are eligible canonical URLs. Exclude aliases, redirects and failed routes. Resolve the helper from the active project and verify it during preparation. If it is missing locally, restore that project’s current published `.claude/scripts/indexnow-submit.py` and dependencies. If the project has no published copy, install the published fleet-shared host-agnostic helper while preserving the project’s overrides and permissions. Global routines must resolve/install the helper into the active project before use. Preserve its host, key and site permissions; never borrow another project’s configuration. Run `python3 .claude/scripts/indexnow-submit.py --urls-file <verified-eligible-urls>` and record its result. Never submit a route merely because it returns 200.
8. **‼️ FINAL STEP — Direct links to every newly created page (REQUIRED, always last).** After the exact live verification (step 6) and IndexNow (step 7), end the run by giving the user a clickable link list of EVERY newly created page from this run, so they can open each one directly in a browser and see it. Rules:
   - One page per line, as a full absolute URL (`https://<BASE_URL>/<path>`) — never a relative path, never a file path, never a route name.
   - Format each line as a markdown link whose text is the page's H1/title: `- [Page Title](https://<BASE_URL>/<path>)`.
   - Include ONLY pages that returned 200 and passed exact reviewed-output verification in step 6. Routes not published or failing exact live verification go in a separate `⚠️ Not live` list underneath with their final status code — never mixed into the clickable list.
   - This list is for NEW pages created this run. If existing pages were significantly enriched (body sections added), add a second, clearly separated `Updated pages` link list in the same format.
   - This must be the LAST section of the final response — nothing after it — so the links are immediately visible and clickable at the end of the run.

## Final response to the user (REQUIRED)
End the run with a short report that includes the **full commit SHA prominently** AND a **Live verification** subsection (one line per created/changed URL → `200 OK` or `FAILED <code>`). Never claim a page shipped without a 200 next to it. Use this exact shape:

```
✅ Pushed to {branch}

Commit SHA: {full 40-char SHA}
Short SHA:  {7-char short SHA}
Remote:     confirmed on origin/{branch}
Files:      {N} changed
Tree:       {actual state; unrelated edits/staging preserved}

GitHub: https://github.com/{owner}/{repo}/commit/{full SHA}

Live verification:
{one line per created/changed URL → 200 OK or FAILED <code>}

🔗 New pages — click to open:
- [{Page Title 1}](https://{BASE_URL}/{path-1})
- [{Page Title 2}](https://{BASE_URL}/{path-2})
- …one line for EVERY newly created page that verified 200

Updated pages (if any were enriched this run):
- [{Page Title}](https://{BASE_URL}/{path})

⚠️ Not live (only if any page failed verification and was reverted):
- https://{BASE_URL}/{path} — FAILED {code}, reverted
```

(Skip the GitHub URL line only if the remote is not GitHub, or if `gh` / git config cannot resolve `{owner}/{repo}`. Never omit the SHA itself.)

If the push failed, STOP and report the failure with the error, the staged-but-unpushed commit SHA, and what the user should do next.

## Reviewer checklist
- ☐ approved publication scope verified; unrelated working files and pre-existing staging preserved
- ☐ commit message references the chart
- ☐ only intended files changed
- ☐ delivery matches the push target
- ☐ final response prominently displays the full commit SHA
- ☐ the actual publication commit exists on the intended remote history and its reviewed file blobs are unchanged
- ☐ IndexNow fired only after deployed-source and exact reviewed-output verification, for eligible canonical HTTP 200 routes
- ☐ every affected route, including shared-template changes, has an HTTP status and exact reviewed-output result in the linked final report; interactive output was hydrated and freshly recaptured
- ☐ the final response ENDS with the `🔗 New pages` clickable-link list — one full absolute URL (markdown link, page title as text) per newly created fully verified page; failed/reverted pages listed separately, never in the clickable list

<!-- mindmap-execution-v1 -->
Before this existing publication step, verify `_mindmap-execution.md` analysis checks and the actual unchanged rendered approvals for every applicable substantive action. Deliver the real approved assets and complete new-page link list; no spec-only asset completion. Preserve existing live verification, growth and IndexNow rules.
<!-- /mindmap-execution-v1 -->

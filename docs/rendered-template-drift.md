# Reviewed shared-template drift at publication

Owner fix, 2026-12-02. Tool: `.claude/tools/rendered-audit.py`. Tests: `TemplateDrift` in `rendered-audit_test.py`.

## The problem

A page's independent review approves an exact rendered snapshot. Sometimes another job's shared layout commit lands on `main` after that approval and before the page is deployed. The page copy is identical, but the live fingerprint differs, and `compare` / `record-pairs` block.

A page at its review cap has no round left to re-approve. Reverting the other job's commit is not acceptable either. The deployment and measurement records could then never close.

## The narrow path

**Step 1 — Prepare mechanical facts.** This consumes no review round.

```bash
python3 .claude/tools/rendered-audit.py template-drift-prepare \
  --approved PREVIEW_SNAPSHOT.json --live LIVE_SNAPSHOT.json --review REVIEW.json \
  --commit DEPLOYED_SHA --template-commit TEMPLATE_SHA --out ACCEPTANCE.json
```

It refuses unless every condition below holds:

- **Template-only commit:** every changed file is under `src/components/`, `src/layouts/`, `src/styles/`, or is a stylesheet outside data/content/utils/pages/public.
- **Already deployed:** the commit is an ancestor of the deployed commit.
- **Not this run's commit:** it is not the publication commit, and it shares no files with it.
- **Landed after approval:** it was committed after the approved capture.
- **Same page apart from layout:** title, H1, canonical, metadata, links and JSON-LD are identical.
- **Copy only moved:** the visible word multiset is identical.
- **Nothing newly hidden:** the live render hides nothing new (no added `hidden`, `aria-hidden`, `sr-only`, or `display:none`).

The skeleton never fills `reviewer`, `verdict` or `evidence`.

**Step 2 — Independent sign-off.** The SAME independent reviewer who approved the page inspects the live difference. It then sets `reviewer`, plus `verdict: "ACCEPT"` and at least 40 characters of `evidence` per route. The page author can never sign.

**Step 3 — Close the deployment.** Pass the signed file with `--template-drift` to `compare` (with `--commit`), `record-deployment` or `record-pairs`. A `record-pairs` run can take one `--template-drift` per review pair; files are matched by approved snapshot hash. Growth and ledger entries carry `templateDrift` (the acceptance hash, commits and reviewer).

## Hard limits

Content, data, schema, link, affiliate or route-logic differences never pass this way. They keep the normal correction and independent-review path under the existing 1/2/3 budget.

The acceptance is bound to these, so changing any of them invalidates it:

- the approved snapshot hash;
- the exact review hash;
- each route's approved and live semantic digests.

This doc deliberately lives outside the hash-bound instruction contracts. Editing `_rendered-page-audit.md` would invalidate every in-flight review's instruction binding.

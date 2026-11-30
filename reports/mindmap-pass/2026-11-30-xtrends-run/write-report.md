# Write report 2026-11-30 xtrends (medicare-noncitizen)
- New page: /guides/medicare-noncitizen-eligibility-february-2027/ (src/data/guides.ts), reviewerNote in src/data/reviewer-notes.ts.
- Writer: content_gen.py write, model claude-opus-5-5 (CONTENT_ANTHROPIC_KEY blocked on credit; served via fallback key CONTENT_ANTHROPIC_KEY_2), 3063 words, claim check 2 passes.
- Post-generation edits (deletions only, no new prose): removed the 32,000/300,000 ratio paragraphs (0.107 untraceable, conflation risk G6), removed all January 4 mentions (G4, omit option), trimmed relatedLinks to the two planned outbound targets (G7).
- Internal links: inbound in medicare-savings-programs (guides.ts) and medicare-vs-medicaid (comparisons.ts) as link-only sentences; outbound to medicare-savings-programs and aca-vs-medicaid. updated dates of existing pages untouched.
- Advisory precheck info-gain flags (internal-proof/boilerplate) are non-blocking; no tested label, no first-party claims.
- Draft meta: drafts/medicare-noncitizen-eligibility-february-2027.json.meta.json

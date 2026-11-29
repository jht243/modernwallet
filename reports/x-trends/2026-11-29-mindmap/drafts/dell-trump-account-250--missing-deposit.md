**Scope:** One new H2 goes directly after `introText` and before "Who Qualifies for the Dell $250." The patch also makes targeted wording corrections elsewhere on this page under CR5. No other sections are rewritten.

**Row records:**
- register: operator (existing guide); new section uses sourced attribution
- page type: guide
- medium: short checklist section in the existing guide → resolved as an ordered `bullets` list with a lead-in and closing paragraphs```json
{
  "slug": "dell-trump-account-250",
  "updatedDate": "2026-11-29",
  "insertSection": {
    "position": "after introText, before section 'Who Qualifies for the Dell $250'",
    "section": {
      "id": "why-you-may-not-see-the-250",
      "heading": "Why You May Not See the $250 in Your Child's Account",
      "content": [
        "If you cannot find Michael Dell's $250 in a child's Trump Account, work through the six checks below in order, starting with whether a parent or guardian has claimed the account.",
        "Dell said in an X post that more than 90% of the 25 million children eligible for his $250 have not had their Trump Accounts claimed, according to [Newsweek](https://www.newsweek.com/michael-dell-says-over-90-of-25m-trump-accounts-he-funded-are-unclaimed-12776527). Newsweek paraphrased the post, so the wording is Newsweek's and the figure comes from Dell."
      ],
      "orderedList": true,
      "bullets": [
        "Claim the account first. You cannot see or control a Trump Account until a parent or guardian claims it, and automatic enrollment alone does not activate the account. Claim it on [trumpaccounts.gov](https://trumpaccounts.gov) or in the official Trump Accounts app; claiming verifies your identity and your relationship to the child. None of the sources we read says whether the $250 posts before the account is claimed, so look for the deposit inside the account after you claim it.",
        "Confirm the birth year. The Dell $250 covers children born from Jan. 1, 2016, through Dec. 31, 2024, according to [Invest America](https://investamerica.org/check-dell-250-eligibility/).
        "Find the ZIP code Treasury had on Sept. 29, 2026. Dell deposits are based on Treasury's ZIP code data as of that date, and the ZIP code cannot be updated to receive a deposit. If your family moved in 2026 and Treasury did not have the new address by Sept. 29, Treasury used the last known address. Children living on military bases are included.",
        "Compare that ZIP code to the $117,300 cutoff. A ZIP code qualifies when its median family income is $117,300 or less, the final cutoff as of Oct. 9, 2026, based on 2020 to 2024 American Community Survey (ACS) 5-year data. Eligibility turns on the child's ZIP code, and your own family's income does not enter the test.",
        "Use family income for that comparison. Invest America's eligibility page treats median family income and median household income as separate measures, and it links to Census Reporter. Newsweek's text of the pledge quotes the original December 2025 framing of \"median household incomes below $150,000,\" which uses a different measure and a higher line than the final $117,300 family income cutoff.",
        "Expect a later deposit for children in foster care. Invest America says funds are reserved for these children and the details are still being determined. Contributions are expected next year."
      ]
    },
    "closingParagraphsAppendedToContent": [
      "The $117,300 line is lower than the original target. Dell's original commitment targeted below $150,000. After automatic enrollment, funding went to the lowest-income ZIP codes first until 25 million children were funded.",
      "Some children stay eligible under the earlier rules. If a parent or guardian claimed the account or submitted Form 4547 before Oct. 1, the child remains eligible under those earlier rules, and Invest America says no further action is needed.",
       To read the ZIP code rules in Invest America's own words, open its [Dell $250 eligibility page](https://investamerica.org/check-dell-250-eligibility/)."
    ]
  },
  "consistencySweep_CR5": {
    "inScopeRoute": "/guides/dell-trump-account-250/ (src/data/guides.ts, Dell record near lines 7963-8007: introText, sections, faqs, any table cells)",
    "edits": [
      {
        "find": "about $118,000",
        "replaceWith": "$117,300",
        "context": "Wherever the phrase describes the ZIP code income cutoff. Where the surrounding sentence names the measure, use \"median family income of $117,300 or less.\""
      },
      {
        "find": "$118,000 (table cells)",
        "replaceWith": "$117,300 median family income (final as of Oct. 9, 2026)",
        "context": "Comparison or eligibility table cells on this page."
      },
      {
        "find": "No application is needed",
        "replaceWith": "Dell deposits are based on Treasury's ZIP code data, and a parent or guardian must claim the Trump Account at [trumpaccounts.gov](https://trumpaccounts.gov) to see or control it.",
        "context": "Every occurrence in introText, body, and FAQ answers. This removes the conflict with the new claim checklist."
      },
      {
        "find": "household income (when attached to the $117,300 or $118,000 cutoff)",
        "replaceWith": "family income",
        "context": "Keep \"household income\" only where the sentence describes the original December 2025 pledge of below $150,000."
      },
      {
        "find": "2016–2024 or 2016-2024",
        "replaceWith": "2016 to 2024",
        "context": "Number-range style rule."
      }
    ],
    "outOfScope": [
      {
        "location": "src/data/guides.ts near line 4214 (sibling guide body)",
        "decision": "Left unchanged in A1.",
        "reason": "WRITE constraint limits A1 to this route. \"About $118,000\" conflicts with Invest America's $117,300, so it is logged as a follow-up correction action."
      },
      {
        "location": "src/data/guides.ts near line 7797 (sibling guide body)",
        "decision": "Left unchanged in A1.",
        "reason": "Same as above. Logged for the follow-up correction action."
      }
    ]
  },
  "reviewerNote": {
    "label": "Publisher's Take",
    "reviewedDate": "2026-11-29",
    "note": "Treasury's September 29 ZIP snapshot can't be updated, so a family that moved this year may be judged on its old address.
  },
  "writerNotes": {
    "newSectionBodyWords": 560,
    "anchor": "anchor-exempt: regulated financial program rules. The section stays source-only (Invest America, trumpaccounts.gov, Newsweek). No client record from the matched set honestly fits a missing-deposit checklist, and no testing or modeling is claimed.",
    "excludedClaims": "more than 22 million, 10,000 activations a day, nearly seven years, ITIN",
    "linkNotes": "Newsweek, trumpaccounts.gov, and Invest America are linked on first mention inside the new section. Michael Dell, Treasury, Census Reporter, and Form 4547 stay plain because no verified URL was supplied; Dell's first-mention link, if any, sits in the existing intro.",
    "claimFraming": "The section never states that an unclaimed account withholds or hides the $250. The over-90% figure is attributed to Dell via Newsweek's paraphrase.",
    "takeaway": "The existing takeaway is unchanged, and no second conclusion is added. The checklist order (claim, birth year, ZIP snapshot, $117,300 family income, foster care) matches the evidence packet's reasoning."
  }
}
```**Publish registration:**```bash
python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/guides/dell-trump-account-250/" --note "Treasury's September 29 ZIP snapshot can't be updated, so a family that moved this year may be judged on its old address. Claim the account first, then compare that ZIP to the \$117,300 family income line before chasing a deposit that may never have been assigned."
```**Phase 4 checks for the auditor:**
- Grep the rendered Dell page for `118,000`, `No application is needed`, and `household income` near the cutoff. All three should be gone except the household-income wording for the original $150,000 pledge.
- Confirm no sentence claims the deposit is withheld before claiming.
- The two sibling-guide locations (around lines 4214 and 7797) still carry "about $118,000." They are explicitly logged for a separate correction action.
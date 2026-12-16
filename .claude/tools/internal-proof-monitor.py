#!/usr/bin/env python3
"""Fleet-Wide Daily Presence + Quality Monitor for Internal Proof Across 29 Owned Fleet Sites.

Upgrades the binary "used / didn't use" check into a non-blocking 5-Signal Presence + Quality
Monitor across our 29 owned fleet sites (default lookback: 24 hours).

STRICT GUARDRAILS:
  1. NEVER touch or flag client/excluded repos (`barrycosta/git-darklight`, `GetOPTHealth/opt-health`,
     `HarmonicaAya/harmonica-ayahuasca-preview`, `jht243/Spin`).
  2. Keep existing valid exemptions intact (regulated medical, psychedelic, legal/policy,
     sanctions trackers, fixed launch schedules, and public-figure biographies).
  3. NEVER block publishing. Strictly observational — surfaces quality gaps by site and routine
     so routines can be tuned or pages queued for refresh without ever stalling publication.

5 QUALITY SIGNALS SCORED ON EVERY NEW NON-EXEMPT PAGE:
  1. Close the Generic Tagline Loophole (Kill False Positives)
  2. Depth & Volume Check (Target: 15%-20% / 150-250+ Word Original Analysis + Multi-Scenario Breakdown + Counterexample)
  3. Above-the-Fold Placement Check (Paragraph 1 Numeric Hook + Top-Half Proof Placement)
  4. Publisher's Take / Reviewer Note Quality & Visibility (Present + Wired to Template + Calm Executive Takeaway in Jonathan's Voice)
  5. Matching Interactive Tool / Calculator Check (Embeds or Calls Out Matching Site Calculator/Tool)
"""
from __future__ import annotations

import argparse
import base64
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import json
from pathlib import Path
import re
import subprocess
import sys
import time

# Guardrail 1: Client and excluded repositories that must NEVER be touched or flagged
EXCLUDED_CLIENT_REPOS = {
    'barrycosta/git-darklight',
    'GetOPTHealth/opt-health',
    'HarmonicaAya/harmonica-ayahuasca-preview',
    'jht243/Spin',
}
EXCLUDED_CLIENT_DOMAINS = {
    'darklightcollection.com',
    'getopt.com',
    'harmonicaayahuasca.com',
    'wearespin.com',
}

# Exact 35 Owned Fleet Sites
OWNED_FLEET_REPOS: tuple[str, ...] = (
    'jht243/americanpivot',
    'jht243/banthebots',
    'jht243/chalkbox',
    'jht243/colombia-concierge',
    'jht243/cuban_insights',
    'jht243/diy-repair-guide',
    'jht243/drones_and_defense',
    'jht243/earnbycreating',
    'jht243/getzen_nomads',
    'jht243/humidor-atlas',
    'jht243/jet-and-beyond',
    'jht243/layer3labs',
    'jht243/longevitybenchmark',
    'jht243/medicalfrontier',
    'jht243/metabolic_journal',
    'jht243/modernwallet',
    'jht243/newparentpicks',
    'jht243/next-court',
    'jht243/orbitalintel',
    'jht243/partygamekit',
    'jht243/pipeflare-site',
    'jht243/prayer-site',
    'jht243/psych_report',
    'jht243/readnext',
    'jht243/relateguide',
    'jht243/safe-to-go',
    'jht243/shavingschool',
    'jht243/the_bot_scout',
    'jht243/thehoaguide',
    'jht243/theindoorreport',
    'jht243/trecklist-web',
    'jht243/undertheload',
    'jht243/ven_biz_network',
    'jht243/vet_tools',
    'jht243/weaponization_fund',
)

CANONICAL_SITE_INFO: dict[str, tuple[str, str]] = {
    'jht243/americanpivot': ('americanpivot.org', 'https://www.americanpivot.org'),
    'jht243/banthebots': ('banthebots.org', 'https://www.banthebots.org'),
    'jht243/chalkbox': ('chalkbox.org', 'https://www.chalkbox.org'),
    'jht243/colombia-concierge': ('colombiadesk.com', 'https://colombiadesk.com'),
    'jht243/cuban_insights': ('cubaninsights.com', 'https://cubaninsights.com'),
    'jht243/diy-repair-guide': ('diyrepairguide.com', 'https://diyrepairguide.com'),
    'jht243/drones_and_defense': ('droneanddefense.com', 'https://www.droneanddefense.com'),
    'jht243/earnbycreating': ('earnbycreating.com', 'https://earnbycreating.com'),
    'jht243/getzen_nomads': ('getzen.cash', 'https://getzen.cash'),
    'jht243/humidor-atlas': ('humidorist.com', 'https://humidorist.com'),
    'jht243/jet-and-beyond': ('jetandbeyond.com', 'https://www.jetandbeyond.com'),
    'jht243/layer3labs': ('layer3labs.io', 'https://www.layer3labs.io'),
    'jht243/longevitybenchmark': ('longevitybenchmark.com', 'https://www.longevitybenchmark.com'),
    'jht243/medicalfrontier': ('medicalfrontier.org', 'https://www.medicalfrontier.org'),
    'jht243/metabolic_journal': ('themetabolicjournal.com', 'https://themetabolicjournal.com'),
    'jht243/modernwallet': ('themodernwallet.com', 'https://www.themodernwallet.com'),
    'jht243/newparentpicks': ('newparentpicks.com', 'https://newparentpicks.com'),
    'jht243/next-court': ('wildcardsport.com', 'https://wildcardsport.com'),
    'jht243/orbitalintel': ('orbitalintel.org', 'https://www.orbitalintel.org'),
    'jht243/partygamekit': ('partygamekit.com', 'https://partygamekit.com'),
    'jht243/pipeflare-site': ('pipeflare.io', 'https://pipeflare.io'),
    'jht243/prayer-site': ('findaprayer.com', 'https://findaprayer.com'),
    'jht243/psych_report': ('mindmedicinelaw.com', 'https://mindmedicinelaw.com'),
    'jht243/readnext': ('readnextguide.com', 'https://readnextguide.com'),
    'jht243/relateguide': ('loveanswers.org', 'https://loveanswers.org'),
    'jht243/safe-to-go': ('safetotravel.org', 'https://safetotravel.org'),
    'jht243/shavingschool': ('shavingschool.com', 'https://www.shavingschool.com'),
    'jht243/the_bot_scout': ('thebotscout.com', 'https://www.thebotscout.com'),
    'jht243/thehoaguide': ('thehoaguide.com', 'https://www.thehoaguide.com'),
    'jht243/theindoorreport': ('theindoorreport.com', 'https://theindoorreport.com'),
    'jht243/trecklist-web': ('trecklist.com', 'https://trecklist.com'),
    'jht243/undertheload': ('undertheload.com', 'https://undertheload.com'),
    'jht243/ven_biz_network': ('caracasresearch.com', 'https://www.caracasresearch.com'),
    'jht243/vet_tools': ('rankandpay.org', 'https://www.rankandpay.org'),
    'jht243/weaponization_fund': ('lawfareclaims.org', 'https://www.lawfareclaims.org'),
}

# Guardrail 2: Regulated medical, psychedelic, legal/policy, and sanctions tracker sites
REGULATED_SITES = {
    'jht243/psych_report',
    'jht243/medicalfrontier',
    'jht243/longevitybenchmark',
    'jht243/modernwallet',
    'jht243/cuban_insights',
    'jht243/ven_biz_network',
    'jht243/weaponization_fund',
}

# Guardrail 2b: Physician-reviewed medical/psychedelic sites that intentionally keep REVIEWER_NOTES quote-free
MEDICAL_NO_QUOTE_SITES = {
    'jht243/longevitybenchmark',
    'jht243/medicalfrontier',
    'jht243/metabolic_journal',
    'jht243/psych_report',
}

# Template-wired Reviewer Note stores by repo (all 35 owned fleet sites)
REVIEWER_NOTE_STORES: dict[str, str] = {
    'jht243/americanpivot': 'src/data/reviewer-notes.ts',
    'jht243/banthebots': 'src/reviewer_notes.py',
    'jht243/chalkbox': 'src/data/reviewer-notes.ts',
    'jht243/colombia-concierge': 'src/data/reviewer-notes.ts',
    'jht243/cuban_insights': 'src/reviewer_notes.py',
    'jht243/diy-repair-guide': 'src/data/reviewer-notes.ts',
    'jht243/drones_and_defense': 'src/data/reviewer-notes.ts',
    'jht243/earnbycreating': 'src/data/reviewer-notes.ts',
    'jht243/getzen_nomads': 'src/reviewer_notes.py',
    'jht243/humidor-atlas': 'src/utils/reviewerNotes.ts',
    'jht243/jet-and-beyond': 'src/data/reviewer-notes.ts',
    'jht243/layer3labs': 'src/utils/reviewerNotes.ts',
    'jht243/longevitybenchmark': 'src/data/reviewer-notes.ts',
    'jht243/medicalfrontier': 'src/data/reviewer-notes.ts',
    'jht243/metabolic_journal': 'src/reviewer_notes.py',
    'jht243/modernwallet': 'src/data/reviewer-notes.ts',
    'jht243/newparentpicks': 'src/data/reviewer-notes.ts',
    'jht243/next-court': 'src/utils/reviewerNotes.ts',
    'jht243/orbitalintel': 'src/data/reviewer-notes.ts',
    'jht243/partygamekit': 'src/data/reviewer-notes.ts',
    'jht243/pipeflare-site': 'lib/reviewer-notes.ts',
    'jht243/prayer-site': 'lib/reviewer-notes.ts',
    'jht243/psych_report': 'src/reviewer_notes.py',
    'jht243/readnext': 'src/data/reviewer-notes.ts',
    'jht243/relateguide': 'src/data/reviewer-notes.ts',
    'jht243/safe-to-go': 'src/data/reviewer-notes.ts',
    'jht243/shavingschool': 'src/data/reviewer-notes.ts',
    'jht243/the_bot_scout': 'src/data/reviewer-notes.ts',
    'jht243/thehoaguide': 'src/data/reviewer-notes.ts',
    'jht243/theindoorreport': 'src/data/reviewer-notes.ts',
    'jht243/trecklist-web': 'src/data/reviewer-notes.ts',
    'jht243/undertheload': 'src/data/reviewer-notes.ts',
    'jht243/ven_biz_network': 'src/reviewer_notes.py',
    'jht243/vet_tools': 'src/reviewer_notes.py',
    'jht243/weaponization_fund': 'src/reviewer_notes.py',
}

# Fleet Interactive Calculators & Tools catalog by repo: list of (tool_route_or_id, trigger_keywords, match_min_hits)
FLEET_CALCULATORS: dict[str, list[tuple[str, tuple[str, ...], int]]] = {
    'jht243/layer3labs': [
        ('/tools/local-ai-hardware-calculator', ('dgx-spark', 'mac-studio', 'ryzen-ai-max', 'ryzen-ai-halo', 'geekom-a9', 'evo-x5', 'rtx-spark', 'local-ai', 'local-llm', 'vram', 'unified-memory'), 1),
        ('/tools/what-llm-can-i-run', ('dgx-spark', 'mac-studio', 'ryzen-ai-max', 'ryzen-ai-halo', 'geekom-a9', 'evo-x5', 'rtx-spark', 'local-ai', 'local-llm'), 1),
        ('/tools/gpu-rent-vs-buy-calculator', ('dgx-spark', 'mac-studio', 'ryzen-ai-max', 'gpu-rent', 'local-ai'), 1),
        ('/tools/wordpress-cost-calculator', ('wordpress', 'get-off-wordpress', 'hostinger-ai-website-builder'), 1),
        ('/roi/ai-receptionist-roi-calculator', ('appointment-scheduling', 'ai-receptionist', 'missed-call', 'telephone-booking'), 1),
        ('/tools/support-savings-calculator', ('agentic-commerce', 'chatgpt-shopping', 'acp-vs-ucp'), 1),
        ('/tools/ai-vendor-evaluation-checklist', ('chatgpt-shopping', 'get-off-wordpress'), 1),
        ('/tools/ai-model-cost-calculator', ('token-pricing', 'api-pricing', 'model-pricing', 'deepseek-pricing', 'claude-pricing', 'gemini-pricing', 'wix-ai-website-builder', 'framer-ai', 'agentic-commerce'), 1),
        ('/tools/llm-routing-cost-calculator', ('token-pricing', 'api-pricing', 'model-pricing', 'claude-pricing', 'gemini-pricing', 'openrouter-pricing'), 1),
        ('/tools/ai-plan-model-picker', ('claude-pricing', 'gemini-pricing', 'chatgpt-pricing', 'cursor-pricing', 'perplexity-pricing'), 1),
        ('/tools/voice-agent-cost-calculator', ('voice-agent', 'speechify-pricing', 'tts', 'voice-generator'), 1),
        ('/tools/ai-workflow-roi-calculator', ('ai-workflow-roi-calculator', 'ai-workflow-roi'), 1),
        ('/tools/missed-call-calculator', ('missed-call-calculator', 'missed-call'), 1),
        ('/tools/ai-readiness-assessment', ('ai-readiness-assessment',), 1),
        ('/tools/ai-overpayment-checker', ('ai-overpayment-checker', 'ai-overpayment'), 1),
        ('/tools/ai-visibility-checker', ('ai-visibility-checker', 'ai-visibility'), 1),
        ('/tools/llms-txt-generator', ('llms-txt-generator', 'llms-txt'), 1),
        ('/tools/ai-crawler-checker', ('ai-crawler-checker', 'ai-crawler'), 1),
        ('/tools/llms-txt-checker', ('llms-txt-checker', 'llms-txt'), 1),
        ('/roi/ai-payback-period-calculator', ('ai-payback-period-calculator', 'ai-payback-period'), 1),
        ('/tools/kv-cache-calculator', ('kv-cache-calculator', 'kv-cache'), 1),
        ('/tools/chief-ai-officer-cost-calculator', ('chief-ai-officer-cost-calculator', 'chief-ai-officer-cost'), 1),
        ('/tools/ai-automation-agency-earnings-calculator', ('ai-automation-agency-earnings-calculator', 'ai-automation-agency-earnings'), 1),
        ('/tools/legal-ai-cost-calculator', ('legal-ai-cost-calculator', 'legal-ai-cost'), 1),
        ('/tools/ai-prompt-generator', ('ai-prompt-generator', 'ai-prompt'), 1),
        ('/tools/ai-construction-company-name-generator', ('ai-construction-company-name-generator', 'ai-construction-company-name'), 1),
        ('/tools/ai-vendor-dpa-builder', ('ai-vendor-dpa-builder', 'ai-vendor-dpa'), 1),
        ('/tools/ai-model-risk-assessment', ('ai-model-risk-assessment',), 1),
    ],
    'jht243/americanpivot': [
        ('/tools/tariff-landed-cost-calculator/', ('tariff', 'landed-cost', 'section-301', 'section-232', 'import-duty', 'customs-duty'), 1),
        ('/tools/reshoring-tco-calculator/', ('reshoring', 'nearshoring', 'offshoring', 'domestic-manufacturing', 'onshoring'), 1),
    ],
    'jht243/banthebots': [
        ('/data-center-map', ('data-center-map',), 1),
        ('/ai-water-calculator', ('ai-water-calculator', 'ai-water'), 1),
        ('/will-ai-replace-my-job', ('will-ai-replace-my-job',), 1),
        ('/no-ai-policy-template', ('no-ai-policy-template',), 1),
    ],
    'jht243/chalkbox': [
        ('/tools/', ('education-com-alternatives', 'hapara-alternatives', 'memrise-alternatives', 'worksheet', 'classroom'), 1),
        ('/assessment/quiz-generator', ('quiz-generator',), 1),
        ('/assessment/test-generator', ('test-generator',), 1),
        ('/assessment/multiple-choice-generator', ('multiple-choice-generator', 'multiple-choice'), 1),
        ('/assessment/vocabulary-quiz-generator', ('vocabulary-quiz-generator', 'vocabulary-quiz'), 1),
        ('/assessment/exit-ticket-generator', ('exit-ticket-generator', 'exit-ticket'), 1),
        ('/assessment/iep-goal-generator', ('iep-goal-generator', 'iep-goal'), 1),
        ('/assessment/report-card-comment-generator', ('report-card-comment-generator', 'report-card-comment'), 1),
        ('/assessment/essay-grader', ('essay-grader',), 1),
        ('/planning/lesson-plan-generator', ('lesson-plan-generator', 'lesson-plan'), 1),
        ('/planning/rubric-generator', ('rubric-generator',), 1),
        ('/planning/syllabus-generator', ('syllabus-generator', 'syllabus'), 1),
        ('/planning/unit-plan-generator', ('unit-plan-generator', 'unit-plan'), 1),
        ('/study/essay-outline-generator', ('essay-outline-generator', 'essay-outline'), 1),
        ('/study/study-guide-maker', ('study-guide-maker', 'study-guide'), 1),
        ('/study/thesis-statement-generator', ('thesis-statement-generator', 'thesis-statement'), 1),
        ('/classroom/classroom-timer', ('classroom-timer',), 1),
        ('/classroom/5-minute-timer', ('5-minute-timer',), 1),
        ('/classroom/10-minute-timer', ('10-minute-timer',), 1),
        ('/classroom/15-minute-timer', ('15-minute-timer',), 1),
        ('/classroom/seating-chart-generator', ('seating-chart-generator', 'seating-chart'), 1),
        ('/classroom/band-seating-chart-generator', ('band-seating-chart-generator', 'band-seating-chart'), 1),
        ('/classroom/group-generator', ('group-generator',), 1),
        ('/classroom/random-name-picker', ('random-name-picker', 'random-name'), 1),
        ('/classroom/jeopardy-game-maker', ('jeopardy-game-maker', 'jeopardy-game'), 1),
        ('/classroom/noise-meter', ('noise-meter',), 1),
        ('/classroom/classroom-scoreboard', ('classroom-scoreboard',), 1),
        ('/classroom/classroom-dashboard', ('classroom-dashboard',), 1),
        ('/study/flashcard-maker', ('flashcard-maker', 'flashcard'), 1),
        ('/study/medical-terminology-flashcards', ('medical-terminology-flashcards',), 1),
        ('/worksheets/bingo-card-generator', ('bingo-card-generator', 'bingo-card'), 1),
        ('/worksheets/crossword-puzzle-maker', ('crossword-puzzle-maker', 'crossword-puzzle'), 1),
        ('/worksheets/word-search-maker', ('word-search-maker', 'word-search'), 1),
        ('/worksheets/handwriting-worksheet-generator', ('handwriting-worksheet-generator', 'handwriting-worksheet'), 1),
        ('/worksheets/math-worksheet-generator', ('math-worksheet-generator', 'math-worksheet'), 1),
        ('/worksheets/spelling-worksheet-generator', ('spelling-worksheet-generator', 'spelling-worksheet'), 1),
        ('/worksheets/vocabulary-worksheet-generator', ('vocabulary-worksheet-generator', 'vocabulary-worksheet'), 1),
        ('/assessment/exit-ticket-tracker', ('exit-ticket-tracker', 'exit-ticket'), 1),
        ('/assessment/standards-mastery-tracker', ('standards-mastery-tracker', 'standards-mastery'), 1),
    ],
    'jht243/colombia-concierge': [
        ('/tools/closing-cost-calculator/', ('closing-cost', 'notary-fee', 'property-purchase', 'buying-property'), 1),
        ('/tools/house-price-converter/', ('cop-to-usd', 'exchange-rate', 'trm', 'send-money', 'wire-transfer'), 2),
        ('/tools/investor-visa-checker/', ('investor-visa', 'm-visa', 'real-estate-visa'), 1),
    ],
    'jht243/cuban_insights': [
        ('/tools/ofac-cuba-sanctions-checker', ('ofac-cuba-sanctions-checker', 'ofac-cuba-sanctions'), 1),
        ('/tools/cuba-prohibited-hotels-checker', ('cuba-prohibited-hotels-checker', 'cuba-prohibited-hotels'), 1),
        ('/tools/cuba-restricted-list-checker', ('cuba-restricted-list-checker', 'cuba-restricted-list'), 1),
        ('/tools/public-company-cuba-exposure-check', ('public-company-cuba-exposure-check', 'public-company-cuba-exposure'), 1),
        ('/tools/can-i-travel-to-cuba', ('can-i-travel-to-cuba',), 1),
        ('/tools/cuba-investment-roi-calculator', ('cuba-investment-roi-calculator', 'cuba-investment-roi'), 1),
        ('/tools/eltoque-trmi-rate', ('eltoque-trmi-rate',), 1),
        ('/tools/ofac-cuba-general-licenses', ('ofac-cuba-general-licenses',), 1),
        ('/tools/havana-safety-by-neighborhood', ('havana-safety-by-neighborhood',), 1),
        ('/tools/sec-edgar-cuba-impairment-search', ('sec-edgar-cuba-impairment-search', 'sec-edgar-cuba-impairment'), 1),
        ('/tools/cuba-visa-requirements', ('cuba-visa-requirements',), 1),
        ('/travel/emergency-card', ('emergency-card',), 1),
    ],
    'jht243/diy-repair-guide': [
        ('/calculators/concrete-calculator', ('concrete', 'slab', 'footing'), 1),
        ('/calculators/stair-stringer-calculator', ('stair', 'stringer', 'riser', 'tread'), 1),
    ],
    'jht243/drones_and_defense': [
        ('/tools/drone-flight-time-calculator/', ('flight-time', 'endurance', 'payload-capacity', 'battery-life', 'combat-radius', 'operational-range'), 1),
        ('/tools/counter-uas-cost-exchange-calculator/', ('counter-uas', 'c-uas', 'c-sUAS', 'drone-swarm', 'interceptor-cost', 'directed-energy'), 1),
        ('/tools/defense-etf-comparison/', ('defense-etf', 'aerospace-etf', 'ita-etf', 'ppa-etf', 'xar-etf'), 1),
        ('/tools/drone-stock-comparison/', ('drone-stock-comparison', 'drone-stocks', 'best-drone-stocks'), 1),
        ('/tools/investor-style-quiz/', ('investor-style-quiz', 'investor-style'), 1),
    ],
    'jht243/earnbycreating': [
        ('/tools/affiliate-earnings-calculator', ('affiliate-marketing', 'affiliate-commission', 'affiliate-income', 'amazon-associates'), 1),
        ('/tools/brand-deal-cpm-calculator', ('brand-deal', 'sponsorship-rate', 'youtube-cpm', 'influencer-rates'), 1),
        ('/tools/creator-hourly-rate-calculator', ('hourly-rate', 'freelance-creator', 'editing-rate'), 1),
        ('/tools/creator-income-goal-calculator', ('creator-income-goal-calculator', 'creator-income-goal'), 1),
        ('/tools/digital-product-profit-calculator', ('digital-products', 'sell-courses', 'gumroad', 'stan-store', 'kajabi'), 1),
        ('/tools/engagement-rate-calculator', ('engagement-rate', 'instagram-engagement', 'tiktok-engagement'), 1),
        ('/tools/media-kit-builder', ('media-kit', 'pitch-brands', 'creator-portfolio'), 1),
        ('/tools/membership-income-calculator', ('patreon', 'substack', 'paid-newsletter', 'membership-site', 'skool'), 1),
    ],
    'jht243/humidor-atlas': [
        ('/humidor-tracker', ('humidor', 'rh', 'boveda', 'seasoning', 'hygrometer'), 1),
        ('/best-cigars-for-beginners', ('best-cigars-for-beginners',), 1),
        ('/tools/cigar-order-cost-comparator', ('cigar-order-cost-comparator', 'cigar-order-cost'), 1),
        ('/tools/humidor-capacity-planner', ('humidor-capacity-planner', 'humidor-capacity'), 1),
        ('/tools/hygrometer-calibration-helper', ('hygrometer-calibration-helper', 'hygrometer-calibration'), 1),
    ],
    'jht243/jet-and-beyond': [
        ('/cost/private-jet-cost-calculator', ('charter', 'jet-card', 'fractional', 'hourly-rate'), 1),
    ],
    'jht243/medicalfrontier': [
        ('/tools/cost-estimator', ('cost-estimator',), 1),
    ],
    'jht243/metabolic_journal': [
        ('/tools/metabolic-score', ('metabolic-score',), 1),
        ('/tools/sleep-score', ('sleep-score',), 1),
        ('/tools/insulin-resistance-calculator', ('insulin-resistance-calculator', 'insulin-resistance'), 1),
        ('/tools/waist-to-hip-ratio-calculator', ('waist-to-hip-ratio-calculator', 'waist-to-hip-ratio'), 1),
        ('/tools/biological-age-calculator', ('biological-age-calculator', 'biological-age'), 1),
        ('/tools/hormone-checker', ('hormone-checker', 'hormone-calculator'), 1),
        ('/tools/peptide-finder', ('peptide-finder', 'peptide-calculator'), 1),
        ('/tools/energy-assessment', ('energy-assessment',), 1),
        ('/assessment/quiz', ('quiz',), 1),
    ],
    'jht243/modernwallet': [
        ('/investing/compound-interest-calculator/', ('compound-interest', 'excel-google-sheets'), 1),
        ('/mortgage/piti-calculator/', ('property-tax-by-state', 'mortgage-payment'), 1),
        ('/mortgage/down-payment-calculator/', ('conforming-loan-limit', 'down-payment'), 1),
        ('/investing/dividend-reinvestment-calculator/', ('dividend-stocks', 'sp500'), 1),
        ('/budget/zero-based-budget-calculator/', ('tiller', 'copilot-money', 'ynab', 'monarch-money', 'budgeting'), 1),
        ('/budget/aca-subsidy-calculator/', ('medicaid-work-requirements', 'aca-vs-medicaid'), 1),
        ('/auto-loan', ('auto-loan',), 1),
        ('/mortgage', ('mortgage',), 1),
        ('/retirement', ('retirement',), 1),
        ('/investing', ('investing',), 1),
        ('/portfolio', ('portfolio',), 1),
        ('/real-estate', ('real-estate',), 1),
        ('/net-worth', ('net-worth',), 1),
        ('/budget', ('budget',), 1),
        ('/tax-resolution', ('tax-resolution',), 1),
        ('/estate-planning', ('estate-planning',), 1),
        ('/probate', ('probate',), 1),
        ('/elder-care', ('elder-care',), 1),
        ('/trump-account', ('trump-account',), 1),
        ('/529-savings-calculator', ('529-savings-calculator', '529-savings'), 1),
        ('/coast-fire', ('coast-fire',), 1),
        ('/business-loan-payoff', ('business-loan-payoff',), 1),
        ('/personal-loan', ('personal-loan',), 1),
        ('/interest-per-day', ('interest-per-day',), 1),
        ('/taxable-vs-tax-deferred', ('taxable-vs-tax-deferred',), 1),
        ('/credit-card-payoff', ('credit-card-payoff',), 1),
        ('/heloc-calculator', ('heloc-calculator',), 1),
        ('/commercial-mortgage-calculator', ('commercial-mortgage-calculator', 'commercial-mortgage'), 1),
        ('/cd-calculator', ('cd-calculator',), 1),
        ('/emergency-fund-calculator', ('emergency-fund-calculator', 'emergency-fund'), 1),
        ('/debt-consolidation-calculator', ('debt-consolidation-calculator', 'debt-consolidation'), 1),
        ('/pto-cashout', ('pto-cashout',), 1),
        ('/iul-calculator', ('iul-calculator',), 1),
        ('/zakat', ('zakat',), 1),
        ('/life-insurance-needs', ('life-insurance-needs',), 1),
        ('/operating-cash-flow', ('operating-cash-flow',), 1),
        ('/cash-conversion-cycle', ('cash-conversion-cycle',), 1),
        ('/merchant-cash-advance', ('merchant-cash-advance',), 1),
        ('/invoice-factoring', ('invoice-factoring',), 1),
        ('/business-line-of-credit', ('business-line-of-credit',), 1),
        ('/self-employment-tax', ('self-employment-tax',), 1),
        ('/mileage-deduction', ('mileage-deduction',), 1),
        ('/freelance-rate', ('freelance-rate',), 1),
        ('/s-corp-tax', ('s-corp-tax',), 1),
        ('/checklists/final-walkthrough-checklist', ('final-walkthrough-checklist', 'final-walkthrough'), 1),
        ('/checklists/first-apartment-checklist', ('first-apartment-checklist', 'first-apartment'), 1),
        ('/checklists/home-buying-checklist', ('home-buying-checklist', 'home-buying'), 1),
        ('/checklists/home-inspection-checklist', ('home-inspection-checklist', 'home-inspection'), 1),
        ('/checklists/home-selling-checklist', ('home-selling-checklist', 'home-selling'), 1),
        ('/checklists/landlord-checklist', ('landlord-checklist', 'landlord'), 1),
        ('/checklists/move-in-move-out-checklist', ('move-in-move-out-checklist', 'move-in-move-out'), 1),
        ('/checklists/moving-checklist', ('moving-checklist',), 1),
        ('/checklists/renting-checklist', ('renting-checklist', 'renting'), 1),
        ('/checklists/house-viewing-checklist', ('house-viewing-checklist', 'house-viewing'), 1),
        ('/annuity-calculator', ('annuity-calculator',), 1),
        ('/charitable-donation-tax-deduction-calculator', ('charitable-donation-tax-deduction-calculator', 'charitable-donation-tax-deduction'), 1),
        ('/credit-card-interest-calculator', ('credit-card-interest-calculator', 'credit-card-interest'), 1),
        ('/debt-to-income-ratio-calculator', ('debt-to-income-ratio-calculator', 'debt-to-income-ratio'), 1),
        ('/expense-ratio-calculator', ('expense-ratio-calculator', 'expense-ratio'), 1),
        ('/florida-amendment-3-calculator', ('florida-amendment-3-calculator', 'florida-amendment-3'), 1),
        ('/hurricane-deductible-calculator', ('hurricane-deductible-calculator', 'hurricane-deductible'), 1),
        ('/hysa-vs-cd-calculator', ('hysa-vs-cd-calculator', 'hysa-vs-cd'), 1),
        ('/inflation-calculator', ('inflation-calculator',), 1),
        ('/loan-payment-calculator', ('loan-payment-calculator', 'loan-payment'), 1),
        ('/mileage-reimbursement-calculator', ('mileage-reimbursement-calculator', 'mileage-reimbursement'), 1),
        ('/mortgage-recast-calculator', ('mortgage-recast-calculator', 'mortgage-recast'), 1),
        ('/portfolio-rebalancing-calculator', ('portfolio-rebalancing-calculator', 'portfolio-rebalancing'), 1),
        ('/roth-vs-traditional-401k-calculator', ('roth-vs-traditional-401k-calculator', 'roth-vs-traditional-401k'), 1),
        ('/social-security-break-even-calculator', ('social-security-break-even-calculator', 'social-security-break-even'), 1),
        ('/social-security-cola-calculator', ('social-security-cola-calculator', 'social-security-cola'), 1),
        ('/social-security-taxable-benefits-calculator', ('social-security-taxable-benefits-calculator', 'social-security-taxable-benefits'), 1),
        ('/student-loan-wage-garnishment-calculator', ('student-loan-wage-garnishment-calculator', 'student-loan-wage-garnishment'), 1),
        ('/tax-bracket-calculator', ('tax-bracket-calculator', 'tax-bracket'), 1),
        ('/trump-account-vs-529-calculator', ('trump-account-vs-529-calculator', 'trump-account-vs-529'), 1),
        ('/retirement/inherited-ira-withdrawal-calculator', ('inherited-ira-withdrawal-calculator', 'inherited-ira-withdrawal'), 1),
        ('/retirement/medicare-irmaa-calculator', ('medicare-irmaa-calculator', 'medicare-irmaa'), 1),
        ('/mileage-deduction/mileage-log-checker', ('mileage-log-checker', 'mileage-log'), 1),
    ],
    'jht243/newparentpicks': [
        ('/tools/breast-pump-chooser', ('breast-pump-chooser',), 1),
        ('/tools/diaper-calculator', ('diaper-calculator',), 1),
        ('/tools/hospital-bag-builder', ('hospital-bag-builder', 'hospital-bag'), 1),
    ],
    'jht243/next-court': [
        ('/tools/padel-court-space-checker', ('padel-court-space-checker', 'padel-court-space'), 1),
        ('/tools/which-new-sport-should-i-try', ('which-new-sport-should-i-try',), 1),
    ],
    'jht243/orbitalintel': [
        ('/tools/satellite-tracker', ('track-space-debris', 'space-debris', 'satellite-deorbit', 'deorbit', 'conjunction', 'space-track'), 1),
        ('/tools/satellite-service-matcher', ('satellite-spectrum', 'constellation', 'starlink', 'ngso'), 1),
        ('/tools/rideshare-payload-fit-calculator', ('rideshare', 'payload', 'cubesat', 'transporter'), 1),
        ('/tools/satellite-imagery-order-planner', ('satellite-imagery-order-planner', 'satellite-imagery-order'), 1),
    ],
    'jht243/partygamekit': [
        ('/tools/secret-santa-generator', ('secret-santa-generator', 'secret-santa-app', 'draw-names', 'name-drawing'), 1),
        ('/tools/white-elephant-generator', ('white-elephant-generator', 'white-elephant'), 1),
        ('/tools/bingo-generator', ('music-bingo', 'bingo-cards', 'bingo-generator'), 1),
        ('/tools/gift-finder', ('gift-finder',), 1),
        ('/tools/questionnaire-builder', ('questionnaire-builder', 'questionnaire'), 1),
        ('/tools/game-night-run-of-show-builder', ('game-night-run-of-show-builder', 'game-night-run-of-show'), 1),
        ('/tools/gift-mailing-deadline-planner', ('gift-mailing-deadline-planner', 'gift-mailing-deadline'), 1),
        ('/tools/printable-treasure-hunt-builder', ('printable-treasure-hunt-builder', 'printable-treasure-hunt'), 1),
        ('/tools/wish-list-maker', ('wish-list-maker', 'christmas-wish-list', 'wishlist-maker'), 1),
    ],
    'jht243/pipeflare-site': [
        ('/tax/crypto-tax-calculator', ('crypto-tax-calculator', 'koinly', 'cointracker', 'tax-loss'), 1),
        ('/staking/crypto-staking-calculator', ('lido-alternatives', 'liquid-staking', 'rocket-pool', 'eth-staking'), 1),
        ('/invest/bitcoin-dca-calculator', ('river-alternatives', 'recurring-bitcoin', 'dca', 'swan-bitcoin'), 1),
        ('/fees/bitcoin-transaction-fee-calculator', ('network-fee', 'mempool', 'utxo', 'sats-to-usd'), 1),
        ('/free/crypto-mining-calculator', ('crypto-mining-calculator', 'crypto-mining'), 1),
        ('/free/crypto-portfolio-calculator', ('crypto-portfolio-calculator', 'crypto-portfolio'), 1),
        ('/price/crypto-profit-calculator', ('crypto-profit-calculator', 'crypto-profit'), 1),
        ('/free/airdrop-readiness-checklist', ('airdrop-readiness-checklist', 'airdrop-readiness'), 1),
    ],
    'jht243/prayer-site': [
        ('/tools/prayer-generator', ('prayer-generator',), 1),
        ('/tools/ask-a-priest', ('ask-a-priest',), 1),
        ('/catholic/saint-prayers/54-day-rosary-novena', ('54-day-rosary-novena',), 1),
        ('/printable/personalized-prayer-cards', ('personalized-prayer-cards',), 1),
        ('/tools/prayer-meeting-planner', ('prayer-meeting-planner', 'prayer-meeting'), 1),
        ('/tools/prayer-request-tracker', ('prayer-request-tracker', 'prayer-request'), 1),
    ],
    'jht243/psych_report': [
        ('/tools/which-psychedelic-quiz', ('which-psychedelic-quiz', 'which-psychedelic'), 1),
        ('/tools/find-retreat', ('find-retreat',), 1),
        ('/tools/find-ketamine-provider', ('find-ketamine-provider',), 1),
        ('/tools/legal-status-by-state', ('legal-status-by-state',), 1),
        ('/tools/ceremony-readiness-quiz', ('ceremony-readiness-quiz', 'ceremony-readiness'), 1),
        ('/tools/medication-safety-checker', ('medication-safety-checker', 'medication-safety'), 1),
        ('/tools/trauma-trigger-healing-map', ('trauma-trigger-healing-map',), 1),
    ],
    'jht243/readnext': [
        ('/tools/series-reading-order', ('books-in-order', 'percy-jackson-books-in-order', 'hunger-games-books-in-order', 'chronological-order'), 1),
        ('/tools/reading-time-calculator', ('do-audiobooks-count-as-reading', 'audiobook', 'reading-speed', 'listening-time'), 1),
        ('/tools/book-gift-finder', ('book-gifts', 'gifts-for-audiobook-lovers', 'gifts-for-kid-book-lovers'), 1),
        ('/tools/what-should-i-read-quiz', ('what-should-i-read-quiz', 'what-should-i-read'), 1),
        ('/tools/ereader-library-compatibility', ('ereader-library-compatibility',), 1),
        ('/tools/book-club-edition-planner', ('book-club-edition-planner', 'book-club-edition'), 1),
    ],
    'jht243/relateguide': [
        ('/tools/attachment-style-quiz', ('attachment-style', 'anxious-attachment', 'avoidant-attachment', 'disorganized-attachment'), 1),
        ('/tools/couples-question-generator', ('questions-for-couples', 'relationship-questions', 'deep-questions-to-ask'), 1),
        ('/tools/date-night-picker', ('date-night-ideas', 'first-date-ideas', 'anniversary-ideas'), 1),
        ('/tools/is-my-partner-cheating-quiz', ('signs-of-cheating', 'emotional-affair', 'micro-cheating', 'infidelity'), 1),
        ('/tools/should-i-stay-quiz', ('should-i-break-up', 'should-i-stay', 'leave-a-relationship'), 1),
        ('/tools/toxic-relationship-quiz', ('toxic-relationship', 'red-flags', 'gaslighting', 'narcissist'), 1),
    ],
    'jht243/safe-to-go': [
        ('/tools/travel-medical-evacuation-cost-calculator/', ('medical-evacuation', 'medevac', 'travel-medical-insurance', 'air-ambulance', 'repatriation'), 1),
        ('/tools/travel-emergency-cash-buffer-calculator/', ('emergency-cash', 'how-much-cash', 'currency-exchange', 'atm-safety', 'cash-vs-card'), 1),
        ('/tools/compare-destinations/', ('safer-than', 'vs-safety', 'compare-destinations', 'which-is-safer'), 1),
    ],
    'jht243/shavingschool': [
        ('/tools/razor-finder', ('razor-finder',), 1),
        ('/tools/beard-style-finder', ('beard-style-finder', 'beard-style'), 1),
        ('/tools/grain-map', ('grain-map',), 1),
        ('/tools/electric-shaver-cost-comparator', ('electric-shaver-cost-comparator', 'electric-shaver-cost'), 1),
        ('/tools/clipper-guard-length-visualizer', ('clipper-guard-length-visualizer', 'clipper-guard-length'), 1),
        ('/tools/grooming-ingredient-filter', ('grooming-ingredient-filter', 'grooming-ingredient'), 1),
    ],
    'jht243/the_bot_scout': [
        ('/tools/robot-roi-payback-calculator/', ('robot-roi', 'automation-roi', 'payback-period', 'raas-pricing', 'cobot-cost', 'humanoid-cost'), 1),
    ],
    'jht243/thehoaguide': [
        ('/tools/hoa-reserve-fund-calculator', ('reserve-study', 'reserve-fund', 'special-assessment', 'fannie-mae-condo'), 1),
        ('/board-toolkit/', ('clickpay-alternatives', 'avigilon-alta-alternatives', 'payhoa', 'buildium', 'appfolio', 'hoa-accounting'), 1),
        ('/who-is-responsible', ('who-is-responsible',), 1),
    ],
    'jht243/theindoorreport': [
        ('/air/air-purifier-lifetime-cost', ('levoit', 'air-purifier', 'airfanta', 'dreo', 'hepa', 'cadr', 'filter-replacement'), 1),
        ('/air/air-purifier-size-for-room', ('levoit', 'air-purifier', 'airfanta', 'dreo', 'cadr'), 1),
        ('/humidity/dehumidifier-size', ('midea', 'dehumidifier', 'humidity', 'pint', 'moisture'), 1),
        ('/water/filter-certification-matcher', ('filter-certification-matcher', 'filter-certification'), 1),
        ('/humidity/condensation-diary', ('condensation-diary',), 1),
    ],
    'jht243/trecklist-web': [
        ('/packing-list/create', ('create',), 1),
        ('/tools/airline-bag-size-checker', ('airline-bag-size-checker', 'airline-bag-size'), 1),
        ('/tools/packed-bag-weight-calculator', ('packed-bag-weight-calculator', 'packed-bag-weight'), 1),
    ],
    'jht243/undertheload': [
        ('/tools/ruck-weight-calculator', ('ruck', 'rucking', 'pack-weight'), 1),
        ('/tools/weighted-vest-weight-calculator', ('weighted-vest', 'vest-weight'), 1),
        ('/tools/loaded-walking-finder', ('loaded-walking-finder', 'loaded-walking'), 1),
        ('/tools/rucking-calorie-calculator', ('rucking-calorie-calculator', 'rucking-calorie'), 1),
    ],
    'jht243/ven_biz_network': [
        ('/tools/bolivar-usd-exchange-rate', ('bolivar-usd-exchange-rate',), 1),
        ('/tools/ofac-venezuela-sanctions-checker', ('ofac-venezuela-sanctions-checker', 'ofac-venezuela-sanctions'), 1),
        ('/tools/ofac-venezuela-general-licenses', ('ofac-venezuela-general-licenses',), 1),
        ('/tools/public-company-venezuela-exposure-check', ('public-company-venezuela-exposure-check', 'public-company-venezuela-exposure'), 1),
        ('/tools/venezuela-investment-roi-calculator', ('venezuela-investment-roi-calculator', 'venezuela-investment-roi'), 1),
        ('/tools/caracas-safety-by-neighborhood', ('caracas-safety-by-neighborhood',), 1),
        ('/tools/sec-edgar-venezuela-impairment-search', ('sec-edgar-venezuela-impairment-search', 'sec-edgar-venezuela-impairment'), 1),
        ('/tools/venezuela-trade-leads', ('venezuela-trade-leads',), 1),
        ('/tools/venezuela-visa-requirements', ('venezuela-visa-requirements',), 1),
        ('/apply-for-venezuelan-visa/planilla', ('planilla',), 1),
        ('/apply-for-venezuelan-visa/declaracion-jurada', ('declaracion-jurada',), 1),
        ('/travel/emergency-card', ('emergency-card',), 1),
    ],
    'jht243/vet_tools': [
        ('/tsp-rmd-calculator', ('vanguard', 'charles-schwab', 'tsp', 'brokerage', 'robo-advisor', 'ira', 'thrift-savings-plan', 'tsp-rmd', 'tsp-withdrawal'), 1),
        ('/va-funding-fee-calculator', ('funding-fee', 'va-loan', 'upstart', 'personal-loan'), 1),
        ('/gi-bill-calculator', ('gi-bill', 'post-9-11', 'education-benefits', 'yellow-ribbon'), 1),
        ('/tools/va-disability-rating-calculator', ('va-disability-rating-calculator', 'va-disability-rating'), 1),
        ('/tools/military-retirement-calculator', ('military-retirement-calculator', 'military-retirement'), 1),
        ('/tools/bah-calculator', ('bah-calculator',), 1),
        ('/tools/military-pay-calculator', ('military-pay-calculator', 'military-pay'), 1),
        ('/tools/crsc-crdp-calculator', ('crsc-crdp-calculator', 'crsc-crdp'), 1),
        ('/tools/sbp-calculator', ('sbp-calculator',), 1),
        ('/tools/va-claim-checklist', ('va-claim-checklist', 'va-claim'), 1),
        ('/tools/secondary-conditions-lookup', ('secondary-conditions-lookup', 'secondary-conditions'), 1),
        ('/tools/bah-comparison', ('bah-comparison',), 1),
        ('/tools/va-back-pay-calculator', ('va-back-pay-calculator', 'va-back-pay'), 1),
        ('/tools/military-retirement-checklist', ('military-retirement-checklist', 'military-retirement'), 1),
        ('/tools/va-claim-eligibility', ('va-claim-eligibility',), 1),
        ('/tools/total-retirement-income-estimator', ('total-retirement-income-estimator', 'total-retirement-income'), 1),
        ('/tools/gi-bill-bah-calculator', ('gi-bill-bah-calculator', 'gi-bill-bah'), 1),
        ('/tools/va-rating-estimator', ('va-rating-estimator', 'va-rating'), 1),
        ('/tools/low-testosterone-symptom-quiz', ('low-testosterone-symptom-quiz', 'low-testosterone-symptom'), 1),
        ('/federal-employees/tsp-withdrawal-calculator', ('tsp-withdrawal-calculator', 'tsp-withdrawal'), 1),
        ('/federal-retirement/fers-calculator', ('fers-calculator',), 1),
        ('/military-pay/marine-corps-pay-calculator', ('marine-corps-pay-calculator', 'marine-corps-pay'), 1),
        ('/military-pay/air-force-pay-calculator', ('air-force-pay-calculator', 'air-force-pay'), 1),
        ('/military-pay/space-force-pay-calculator', ('space-force-pay-calculator', 'space-force-pay'), 1),
        ('/military-pay/coast-guard-pay-calculator', ('coast-guard-pay-calculator', 'coast-guard-pay'), 1),
        ('/military-pay/national-guard-pay-calculator', ('national-guard-pay-calculator', 'national-guard-pay'), 1),
        ('/tools/terminal-leave-calculator', ('terminal-leave-calculator', 'terminal-leave'), 1),
        ('/military-pay/army-bonus', ('army-bonus',), 1),
        ('/military-pay/navy-bonus', ('navy-bonus',), 1),
        ('/military-pay/air-force-bonus', ('air-force-bonus',), 1),
        ('/military-pay/basic-allowance-housing', ('basic-allowance-housing',), 1),
        ('/tools/gi-bill-budget-calculator', ('gi-bill-budget-calculator', 'gi-bill-budget'), 1),
        ('/tools/coast-guard-sea-pay-planner', ('coast-guard-sea-pay-planner', 'coast-guard-sea-pay'), 1),
        ('/tools/pcs-cash-flow-planner', ('pcs-cash-flow-planner', 'pcs-cash-flow'), 1),
    ],
    'jht243/weaponization_fund': [
        ('/tools/eligibility-check', ('eligibility-check', 'eligibility-calculator'), 1),
    ],
}

# Exclude non-article navigation, IA, taxonomy, author, and ledger JSON/TS files in data/ and lib/
CONTENT_PATH_RE = re.compile(
    r'^('
    r'(?:src/)?data/(?!ia(?:\.|[-_])|related(?:\.|[-_])|links?(?:\.|[-_])|nav(?:igation)?(?:\.|[-_])|menu(?:\.|[-_])|categor(?:y|ies)|destinations(?:\.|[-_])|clusters?(?:\.|[-_])|hubs?(?:\.|[-_])|routes?(?:\.|[-_])|redirects?(?:\.|[-_])|taxonom(?:y|ies)|authors?(?:\.|[-_])|team(?:\.|[-_])|site(?:\.|[-_])|config(?:\.|[-_])|tested-methods|placement|testing-|alternatives-pages|sponsored|affiliate|paid-placements|reviewer-notes|pricing|gear-prices|search-index|sitemap|ledger|backlog|snapshot|seeds?(?:\.|[-_])|[^/]*[-_]seeds?\.)[^/]+\.(?:ts|tsx|json)|'
    r'(?:src/)?data/(?:alternatives|explainers|toolPages)/[^/]+\.json|'
    r'(?:src/)?data/(?:autocomplete-pass|search-gap|guides|articles|posts|pages|spokes)/[^/]+\.(?:ts|tsx|json)|'
    r'lib/(?!rates|utils|seo|sitemap|schema|constants|ia|related|nav|navigation)[^/]*(?:content|trends|guides|articles|posts|alternatives|comparisons|reviews)[^/]*\.(?:ts|tsx|json)|'
    r'scripts/(?:vr|kw|sg|xtr)[0-9a-z_]+\.py|'
    r'src/content/.*\.(?:md|mdx|json)|'
    r'content/.*\.(?:md|mdx|json)|'
    r'posts/.*\.(?:md|mdx)'
    r')$'
)
BIOGRAPHY_PATH_RE = re.compile(
    r'^(?:src/)?content/(?:people|person|bio|bios|biographies|authors|executives|founders)/|'
    r'/(?:people|person|bio|bios|biographies|authors|executives|founders)/|'
    r'(?:^|/)who-is-[a-z0-9-]+(?:/|\.(?:md|mdx|json|ts|tsx)$|$)',
    re.I,
)
LEGAL_POLICY_EXPLAINER_RE = re.compile(
    r'/explainers/(?:trump-ai-vetting-executive-order|biden-ai-executive-order-14110|genesis-mission-executive-order|trump-ai-executive-orders|tricare-myauth-login|tricare-for-life-(?:claims-address|dental-vision-hearing-aids))|'
    r'/guides/hud-mixed-status-housing-rule|'
    r'/hoa-rules-rights/(?:hoa-super-priority-lien-states|do-hoa-liens-expire)|'
    r'/technology/orbital-debris-mitigation-standard-practices-explained',
    re.I,
)
SKIP_MSG_PATTERNS = (
    '[skip-content]',
    'indexing-pass',
    'internal link',
    'paid placement',
    'paid-placement',
    'page-1-2-no-clicks-pass',
    'upgrade editorial identity',
    ': receipts',
    'revert /',
    'audit fix /',
    'fact fix /',
    'fix queue:',
    'partner upsells:',
    'checkout rescues:',
    'omit archived',
    'ledger:',
    'queue:',
    '(presentation only)',
    'readable tables',
)
SKIP_MSG_PREFIXES = (
    'chore(',
    'fix(review-policy)',
    'fix(verify-live-urls)',
    'fix(alternatives-daily)',
    'fix(alternatives-builder)',
    'fix(search-gap)',
    'feat(mindmap)',
    'feat(eeat)',
    'feat(trust',
    'feat(seo',
    'feat(geo',
    'feat(tested)',
    'feat(layouts)',
    'affiliate:',
)

# Signal 1: Generic boilerplate phrases that do NOT count as internal proof unless backed by real math/testing/benchmarks/survey(N>=25)
GENERIC_TAGLINE_RE = re.compile(
    r'at\s+layer3\s*labs,\s+we\s+(?:build|run|design|help|implement|operate|advise|map|audit|inspect)[^.!?\n]*[.!?]?|'
    r'we\s+build\s+and\s+(?:run|operate)\s+(?:ai\s+)?systems\s+inside\s+(?:other\s+people\'?s|client)\s+businesses[^.!?\n]*[.!?]?|'
    r'we\s+build\s+(?:custom\s+)?(?:artificial\s+intelligence\s+\(ai\)\s+|ai\s+)?(?:agents|workflow\s+automations?|integrations)[^.!?\n]*[.!?]?|'
    r'we\s+(?:audit|inspect)\s+(?:workflow\s+security|software\s+architectures|site\s+requirements|operational\s+security)[^.!?\n]*[.!?]?|'
    r'in\s+our\s+review\s+of\s+(?:the\s+)?(?:primary|published|official|vendor)\s+(?:program\s+)?(?:docs|documentation|documents|pricing|sources)[^.!?\n]*[.!?]?|'
    r'based\s+on\s+our\s+reading\s+of\s+(?:the\s+)?[a-z0-9\'\s,&-]{0,45}(?:published|official|primary)\s+(?:pricing\s+)?(?:pages|docs|documentation)[^.!?\n]*[.!?]?|'
    r'we\s+(?:read|reviewed|checked|inspected)\s+(?:the\s+)?(?:official\s+|published\s+|primary\s+|vendor\s+)?(?:documentation|docs|pricing\s+pages?|terms|sources)[^.!?\n]*[.!?]?|'
    r'(?:on|in)\s+the\s+(?:pages?|sources?|docs?)\s+we\s+(?:could\s+read|read|reviewed|checked|saved)|'
    r'at\s+(?:readnext|the\s+modern\s+wallet|pipeflare|orbitalintel|the\s+bot\s+scout|the\s+hoa\s+guide|chalkbox),\s+we\s+(?:line\s+up|lay\s+out|compare|track|read\s+every\s+price\s+move|evaluate)[^.!?\n]*[.!?]?',
    re.I,
)

# Substantive proof signals (evaluated AFTER stripping generic boilerplate taglines)
SUBSTANTIVE_MATH_RE = re.compile(
    r'worked\s+cost\s+(?:example|model)|'
    r'in\s+our\s+(?:internal\s+)?(?:cost|price|unit-cost|cost-per-serving|per-serving|per-door|per-unit|fee-and-fx|transfer-cost|scenario|specification|sizer|packing|fleet-readiness|procurement|site-readiness|workload|token|tco|break-even|margin|vram|bandwidth|two-year|24-month|3-year|annual|orbital(?:\s+cadence)?(?:\s+and\s+power)?|cadence|power|hardware(?:\s+and\s+memory)?|memory|room-sizing|governance|provenance|storage|battery)\s+(?:modeling|analysis|calculation|comparison|translation|breakdown|evaluation|matrix)|'
    r'in\s+our\s+(?:internal\s+modeling|internal\s+calculation|internal\s+price\s+calculation|calculated\s+comparison|simple\s+arithmetic\s+from\s+the\s+published\s+figures|scenario\s+modeling|specification\s+modeling)|'
    r'(?:across|comparing)\s+(?:three|3)\s+(?:standardized\s+|common\s+|production\s+|representative\s+|verified\s+|publishing\s+|hardware\s+|recording\s+|buyer\s+|travel\s+|carry-on\s+|procurement\s+|site-readiness\s+|deployment\s+|observing\s+|hoa\s+|community\s+|transfer\s+|launch\s+|payload\s+|supplement\s+)?(?:workloads?|scenarios?|profiles?|provenance\s+scenarios?|sizes?|tiers?)|'
    r'(?:buyer|procurement|operator|hoa|board)\s+(?:verification|readiness|decision)\s+(?:checklist|matrix)|'
    r'we\s+modeled\b|we\s+calculated\b|calculated\s+(?:directly\s+)?from\s+(?:amd|apple|nvidia|order\s+da|[a-z0-9_-]+\'s)\s+|'
    r'break-even\s+(?:is\s+where|threshold|point|month|apr|rule|step|transfers|hours|balance|counterexample|member|members|unit|units|door|doors|mass|kg)|breaks\s+even\s+at|'
    r'10-page\s+pdfs?|30-minute\s+meetings?|8-hour\s+workdays?|22\s+workdays|260\s+workdays|'
    r'scenariotable',
    re.I,
)
SUBSTANTIVE_LIVE_OR_TEST_RE = re.compile(
    r'\(tested\s+20\d\d\)|howwetested|in\s+our\s+(?:internal\s+)?testing\b|we\s+tested\b|read\s+and\s+reviewed\b|'
    r'live\s+(?:free-tier|sandbox|cli|api|workspace)\s+(?:test|probe|check|run|observation)|'
    r'we\s+ran\s+timeline\s+assembly\s+on\s+free-tier\s+cuts\s+first',
    re.I,
)
SUBSTANTIVE_OPERATOR_RE = re.compile(
    r'working\s+with\s+(?:over\s+\d+|a\s+|an\s+|several\s+|multiple\s+)?(?:small\s+medical\s+practices|small\s+business\s+founders|client|law\s+firms|hoa|condo|doctors|physicians|operators|executive)|'
    r'based\s+on\s+our\s+work\s+(?:with|optimizing|across)\s+(?:over\s+\d+|[a-z0-9\s-]{3,40})|'
    r'in\s+our\s+(?:client\s+)?(?:engagement|rollout|implementation|conversations|work)\s+with\b|'
    r'across\s+(?:the\s+\d+\s+|our\s+)(?:sites|publications|properties|portfolio)\s+we\s+(?:build\s+and\s+)?operate|'
    r'at\s+(?:dapper\s+labs|horizen\s+labs|amazon|uber)\b|1\.5m\s+users|60,000\s+daily\s+players|\$200m\+',
    re.I,
)
SURVEY_N_RE = re.compile(
    r'(?:reader\s+survey|reader\s+poll|our\s+survey\s+of|calculator\s+usage|tool\s+usage)[^.\n]{0,140}?\b(?:n\s*[=:]\s*(\d+)|(\d{2,6})\s+(?:respondents|readers|calculator\s+runs|runs|sessions|submissions|operators\s+surveyed))\b',
    re.I,
)

# Backwards-compatible regex export used by callers/tests, now excluding bare generic taglines
INTERNAL_SIGNAL_RE = re.compile(
    r'\(tested\s+20\d\d\)|howwetested|worked\s+cost\s+example|'
    r'in\s+our\s+(?:internal\s+)?(?:testing|cost|scenario|workload|token|tco|break-even|modeling|analysis|calculation)|'
    r'we\s+tested\b|we\s+modeled\b|we\s+calculated\b|read\s+and\s+reviewed\b|'
    r'in\s+our\s+(?:client\s+)?(?:conversations|engagement|work)\s+with\b|'
    r'based\s+on\s+our\s+work\s+(?:with|optimizing|across)\s+over\s+\d+|'
    r'reader\s+survey|reader\s+poll|scenariotable|break-even',
    re.I,
)

COUNTEREXAMPLE_RE = re.compile(
    r'what\s+would\s+change\s+our\s+(?:answer|guidance|recommendation|verdict)|'
    r'when\s+[^\n.]{2,50}\s+is\s+(?:still\s+)?the\s+better\s+fit|'
    r'who\s+this\s+is\s+not\s+for|'
    r'counterexample|break-even|breaks\s+even|crossover|reverses|flips|'
    r'cheaper\s+when|wins\s+when|better\s+fit\s+when|walk\s+away\s+if|stay\s+on\s+|skip\s+[a-z0-9\s-]{2,35}\s+(?:if|when|unless)',
    re.I,
)

P1_CONCRETE_NUMBER_RE = re.compile(
    r'(?:\$|USD\s*|EUR\s*|GBP\s*|CAD\s*|AUD\s*|£)\s*\d+(?:,\d{3})*(?:\.\d+)?|'
    r'\b\d+(?:\.\d+)?(?:-\s*|\s*)(?:%|percent|x\b|gb/s|tb/s|gb\b|tb\b|mb\b|mhz|ghz|watts?|w\b|kwh|lbs?\b|pounds?\b|kg\b|kilograms?\b|oz\b|ounces?\b|liters?\b|l\b|inches?\b|inch\b|in\b|cm\b|mm\b|miles?|km\b|fps\b|p\b|bps\b|basis\s+points?|petabytes?)|'
    r'\b\d+(?:,\d{3})+\s+(?:transfers?|transactions?|credits?|tokens?|users?|seats?|invoices?|minutes?|hours?|days?|months?|years?|pdfs?|satellites?|fragments?|objects?|miles?|machines?|models?)|'
    r'\b\d+(?:\.\d+)?(?:-\s*|\s+)(?:transfers?|transactions?|credits?|tokens?|seats?|invoices?|minutes?|hours?|days?|months?|years?|workdays?|pdfs?|books?|novels?|prequels?|companions?|tiers?|plans?|models?|encoders?|languages?|links?|providers?|options?|parameters?|b-parameter|dimensions?|satellites?|million\s+machines?|Wait)|'
    r'10\^\d+',
    re.I,
)

# Weak Publisher's Take detector: flags notes that merely restate vendor catalog boilerplate or robotic AI clichés
STRONG_NOTE_FRICTION_OR_WALKAWAY_RE = re.compile(
    r'\b(?:'
    r'need|needs|careful|ensure|avoid|before|however|if\s+you|if\s+your|makes?\s+(?:much\s+)?more\s+(?:financial\s+)?sense|'
    r'better\s+off|saves?\s+the\s+most|momentum|overlook|surprise|upfront|always\s+review|always\s+check|'
    r'walk\s+away|skip\s+|stay\s+on\s+|stick\s+with|don\'?t\s+buy|don\'?t\s+judge|don\'?t\s+build|'
    r'only\s+makes\s+sense\s+when|only\s+if\s+you|unless\s+you|bottleneck|rework\s+loops?|blind\s+spots?'
    r')\b',
    re.I,
)
WEAK_PRICING_RESTATEMENT_NOTE_RE = re.compile(
    r'easiest\s+to\s+judge\s+by\s+what\s+\w+\s+itself\s+states|'
    r'check\s+the\s+plan\s+amounts\s+for\s+your\s+location\s+before\s+you\s+build|'
    r'second\s+term\s+is\s+billed\s+at\s+the\s+renewal\s+rate\s+\w+\s+states|'
    r'pricing\s+page\s+does\s+not\s+say\s+what\s+one\s+credit\s+buys|'
    r'only\s+free\s+until\s+you\s+need\s+a\s+custom\s+domain,\s+payments\s+or\s+your\s+own\s+branding|'
    r'shares\s+a\s+name\s+with\s+the\s+agency,\s+but\s+\w+\s+says\s+the\s+agency\s+has\s+no\s+affiliation|'
    r'mathematical\s+modeling\s+shows.*cannot\s+be\s+discounted\s+for\s+individuals\s+seeking',
    re.I,
)


def _has_substantive_internal_proof(text: str) -> tuple[bool, list[str], bool]:
    """Return `(has_valid_proof, detected_proof_types, had_generic_tagline)`.

    Closes Signal 1 (Generic Tagline Loophole): strips boilerplate phrases like
    'At Layer3Labs, we build and run AI systems...' or 'In our review of primary docs...'
    before checking for real scenario math, hands-on/sandbox testing, verified operator
    experience, or reader survey/tool data (N >= 25).
    """
    raw = text or ''
    had_tagline = bool(GENERIC_TAGLINE_RE.search(raw))
    cleaned = GENERIC_TAGLINE_RE.sub(' ', raw)

    proof_types: list[str] = []
    if SUBSTANTIVE_LIVE_OR_TEST_RE.search(cleaned):
        proof_types.append('hands_on_or_live_sandbox_test')
    if SUBSTANTIVE_OPERATOR_RE.search(cleaned):
        proof_types.append('client_and_operator_experience')
    if SUBSTANTIVE_MATH_RE.search(cleaned) or (
        (
            re.search(r'["\']?(?:scenarioTable|table)["\']?\s*:\s*\{', cleaned)
            or re.search(r'<table\b[\s\S]*?<tr[\s\S]*?<tr', cleaned, re.I)
        )
        and re.search(r'(?:\$\s*\d|\b\d+(?:\.\d+)?\s*(?:%|credits?|months?|years?|days?|hours?|minutes?|recordings?|languages?|gb\b|tb\b|tops\b))', cleaned, re.I)
    ):
        proof_types.append('internal_cost_or_spec_modeling')
    for sm in SURVEY_N_RE.finditer(cleaned):
        n_val = int(sm.group(1) or sm.group(2) or 0)
        if n_val >= 25:
            proof_types.append('proprietary_reader_survey_or_tool_data')
            break

    return (len(proof_types) > 0, proof_types, had_tagline)


def _infer_routine_from_message(msg: str) -> str:
    low = (msg or '').lower()
    if 'people radar' in low or 'people-radar' in low:
        return 'people-radar'
    if 'mindmap pass' in low or 'mindmap-pass' in low:
        return 'podcast-pain-pass' if 'podcast' in low else 'mindmap-pass'
    if 'why-is-' in low or 'price-move' in low:
        return 'price-move-pass'
    if 'alternatives' in low and ('publish ' in low or 'wip ' in low or 'add ' in low or low.startswith('alternatives')):
        return 'alternatives-daily'
    for name in (
        'alternatives-daily',
        'podcast-pain-pass',
        'price-move-pass',
        'amazon-gear-radar',
        'comparison-miner',
        'autocomplete-paa',
        'search-gap',
        'question-gap',
        'striking-distance',
        'hype-radar',
        'news-radar',
        'people-radar',
        'x-trends',
        'visitor-requests',
        'vertical-roundup',
        'vendor-roundup',
        'trend-pass',
    ):
        if name in low:
            return name
    m = re.match(r'^([a-z0-9_-]+):', low)
    return m.group(1) if m else 'content-publish'


def _normalize_routine_label(routine: str) -> str:
    """Map verbose brief file paths to canonical routine family names for hotspot aggregation."""
    r = (routine or 'unknown').strip()
    low = r.lower()
    if 'alternatives' in low:
        return 'alternatives-daily'
    if 'podcast-pain' in low:
        return 'podcast-pain-pass'
    if 'price-move' in low:
        return 'price-move-pass'
    if 'people-radar' in low:
        return 'people-radar'
    if 'hype-radar' in low or '-hype-' in low:
        return 'hype-radar'
    if 'x-trends' in low or 'xtrends' in low:
        return 'x-trends'
    if 'tool-usage' in low:
        return 'tool-usage-pass'
    if 'trend-lane' in low or 'trend-pass' in low:
        return 'trend-pass'
    if 'search-gap' in low:
        return 'search-gap'
    if 'autocomplete' in low or 'keyword-pass' in low:
        return 'mindmap-autocomplete'
    if 'ai-shopping-agents' in low or 'local-ai-pc' in low or 'mindmap-pass' in low:
        return 'mindmap-pass'
    return r


def _canonical_repo_for_name(repo_or_site: str) -> str:
    s = (repo_or_site or '').strip()
    if not s:
        return ''
    s_low = s.lower()
    s_host = re.sub(r'^https?://', '', s_low).split('/')[0].removeprefix('www.')
    if (
        s in EXCLUDED_CLIENT_REPOS
        or s_low in {r.lower() for r in EXCLUDED_CLIENT_REPOS}
        or s_low in EXCLUDED_CLIENT_DOMAINS
        or s_host in EXCLUDED_CLIENT_DOMAINS
    ):
        return 'EXCLUDED'
    s_flat = re.sub(r'[-_]', '', s_low)
    if (
        any(ex in s_low or re.sub(r'[-_]', '', ex) in s_flat for ex in ('git-darklight', 'opt-health', 'harmonica-ayahuasca', 'darklightcollection', 'wearespin'))
        or s_low in ('spin', 'jht243/spin')
    ):
        return 'EXCLUDED'
    if s_low.startswith(('layer3-mindmap-', 'layer3-')) or s_host == 'layer3labs.io' or re.sub(r'[-_]', '', s.split('/')[-1].lower()) == 'layer3labs':
        return 'jht243/layer3labs'
    leaf = s.split('/')[-1]
    leaf_low = re.sub(r'^(?:proof[-_]?backfill|backfill|worktree|wt)[-_]+', '', leaf.lower())
    leaf_norm = re.sub(r'[-_]', '', leaf_low)
    if leaf_norm == 'metabolichealth':
        return 'jht243/metabolic_journal'
    for full_repo in OWNED_FLEET_REPOS:
        repo_leaf = full_repo.split('/')[-1]
        if leaf_low == repo_leaf.lower() or leaf_norm == re.sub(r'[-_]', '', repo_leaf.lower()):
            return full_repo
    for full_repo, (dom, _) in CANONICAL_SITE_INFO.items():
        dom_low = dom.lower().removeprefix('www.')
        if s_low == dom_low or s_host == dom_low or leaf_norm == re.sub(r'[-_]', '', dom_low):
            return full_repo
    # Match longest `OWNED_FLEET_REPOS` base name when candidate starts with `<base>-` or `<base>_` (after normalizing `-`/`_`),
    # e.g. `thehoaguide-wt`, `modernwallet-wt`, `orbitalintel-wt`, `drones_and_defense_fix_20261130`, `colombia-concierge-mindmap-schools`
    leaf_dash = re.sub(r'[-_]+', '-', leaf_low).strip('-')
    for full_repo in sorted(OWNED_FLEET_REPOS, key=lambda r: len(r), reverse=True):
        repo_dash = re.sub(r'[-_]+', '-', full_repo.split('/')[-1].lower()).strip('-')
        repo_norm = repo_dash.replace('-', '')
        if leaf_dash.startswith(repo_dash + '-'):
            return full_repo
        if leaf_norm.startswith(repo_norm) and re.match(r'^(?:fix|backfill|worktree|wt|mindmap|pass|202\d)', leaf_norm[len(repo_norm):]):
            return full_repo
    if '/' in s:
        return s
    return f'jht243/{s}'


def _is_genuinely_exempt(rec: dict, full_repo: str) -> bool:
    """Guardrail 2: Keep valid regulated medical, psychedelic, legal/policy, sanctions, fixed-schedule, and biography exemptions intact."""
    routine_low = str(rec.get('routine') or '').lower()
    route_str = str(rec.get('route') or '')
    page_cat = str(rec.get('pageCategory') or '').lower()
    is_alt = (
        'alternatives' in routine_low
        or route_str.startswith(('/alternatives/', '/compare/'))
        or route_str.rstrip('/').endswith('-alternatives')
        or page_cat == 'alternatives-evaluation'
    )
    why_low = str(rec.get('whyNotUsed') or '').lower()
    is_bio_why = bool(
        not is_alt
        and re.search(
            r'\b(?:public-figure\s+biograph\w*|short\s+biography\s+of\s+reported\s+facts|biographical\s+profile)\b',
            why_low,
        )
    )
    if (
        'people-radar' in routine_low
        or (not is_alt and BIOGRAPHY_PATH_RE.search(route_str))
        or page_cat == 'public-figure-biography'
        or is_bio_why
    ):
        return True
    if LEGAL_POLICY_EXPLAINER_RE.search(route_str):
        return True
    if full_repo == 'jht243/prayer-site' and (route_str.startswith('/prayers/') or '/prayers/' in route_str) and not is_alt:
        return True
    if full_repo in ('jht243/psych_report', 'jht243/medicalfrontier', 'jht243/longevitybenchmark', 'jht243/metabolic_journal', 'jht243/cuban_insights', 'jht243/ven_biz_network', 'jht243/weaponization_fund'):
        return not is_alt
    if full_repo == 'jht243/modernwallet' and not is_alt and not rec.get('usedInternalProof'):
        return True
    if not rec.get('usedInternalProof') and rec.get('legitimateExemption'):
        return True
    return False


def _normalize_logged_exemption(rec: dict, full_repo: str) -> dict:
    """Apply consistent regulated-domain / biographical / policy exemption rules to logged rows."""
    if full_repo in CANONICAL_SITE_INFO:
        rec['site'] = CANONICAL_SITE_INFO[full_repo][0]
    rec['repoFull'] = full_repo
    if _is_genuinely_exempt(rec, full_repo):
        rec['legitimateExemption'] = True
    return rec


def _route_keys_for_filename_or_route(val: str) -> list[str]:
    s = (val or '').strip()
    if not s:
        return []
    if s.startswith('/'):
        norm = '/' + s.strip('/')
        leaf = '/' + norm.strip('/').split('/')[-1]
        return list(dict.fromkeys([norm, leaf]))
    p = Path(s)
    stem = p.stem.strip('/')
    if not stem:
        return [s]
    return list(dict.fromkeys([s, f'/{stem}']))


def _slug_for_content_file(fname: str) -> str:
    """Return the route slug for one content file; `content/compare/index.md` is `/compare`, not `/index`."""
    p = Path(fname)
    if p.stem != 'index':
        return p.stem
    parts = list(p.parent.parts)
    if parts[:1] == ['src']:
        parts = parts[1:]
    if parts[:1] in (['content'], ['posts']):
        parts = parts[1:]
    return '/'.join(parts) or p.stem


def _discover_fleet_repos() -> list[tuple[str, str]]:
    """Return the 29 owned fleet site repositories, strictly excluding client/excluded repos."""
    return [(r, 'main') for r in OWNED_FLEET_REPOS if r not in EXCLUDED_CLIENT_REPOS]


def _local_scratch_root(full_repo: str) -> Path | None:
    rname = full_repo.split('/')[-1]
    cand = Path.home() / '.gemini/antigravity/scratch' / rname
    if cand.is_dir():
        return cand
    return None


def _fetch_file_text_at_ref(full_repo: str, filename: str, ref: str) -> str:
    if full_repo in EXCLUDED_CLIENT_REPOS:
        return ''
    proc = subprocess.run(
        ['gh', 'api', f'repos/{full_repo}/contents/{filename}?ref={ref}', '--jq', '.content'],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0 or not proc.stdout.strip():
        return ''
    try:
        return base64.b64decode(proc.stdout).decode('utf-8', errors='ignore')
    except Exception:
        return ''


def _extract_balanced_block(text: str, pos: int) -> str:
    start = text.rfind('{', max(0, pos - 4000), pos)
    while start != -1:
        depth = 0
        in_str = None
        esc = False
        end = -1
        limit = min(len(text), start + 150000)
        for i in range(start, limit):
            ch = text[i]
            if esc:
                esc = False
                continue
            if ch == '\\':
                esc = True
                continue
            if in_str:
                if ch == in_str:
                    in_str = None
                continue
            if ch in ('"', "'", '`'):
                in_str = ch
                continue
            if ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
                if depth == 0:
                    end = i + 1
                    break
        if end != -1 and end > pos:
            return text[start:end]
        start = text.rfind('{', max(0, start - 4000), start)
    return text[max(0, pos - 1000):min(len(text), pos + 35000)]


_REPO_FILE_CACHE: dict[tuple[str, str], str] = {}
_REPO_RN_CACHE: dict[str, dict[str, str]] = {}

_GIT_TRANSIENT_LOCK_RE = re.compile(
    r'index\.lock|cannot\s+lock\s+ref|unable\s+to\s+lock|shallow\.lock|head\.lock|another\s+git\s+process\s+seems\s+to\s+be\s+running',
    re.I,
)


def _run_git_cmd(
    args: list[str],
    timeout: float | None = None,
    retry_delay: float = 1.0,
) -> subprocess.CompletedProcess[str]:
    """Run a local `git` command safely, retrying once after `retry_delay` on transient `.git/index.lock` / ref-lock races."""
    run_kwargs: dict = {'capture_output': True, 'text': True}
    if timeout is not None:
        run_kwargs['timeout'] = timeout
    for attempt in range(2):
        try:
            proc = subprocess.run(args, **run_kwargs)
        except subprocess.CalledProcessError as exc:
            err_txt = f"{exc.stderr or ''}\n{exc.stdout or ''}\n{exc}"
            if attempt == 0 and _GIT_TRANSIENT_LOCK_RE.search(err_txt):
                time.sleep(retry_delay)
                continue
            return subprocess.CompletedProcess(
                args,
                exc.returncode or 1,
                stdout=exc.stdout or '',
                stderr=exc.stderr or str(exc),
            )
        except (subprocess.SubprocessError, OSError) as exc:
            err_txt = str(exc)
            if attempt == 0 and _GIT_TRANSIENT_LOCK_RE.search(err_txt):
                time.sleep(retry_delay)
                continue
            rc = 124 if isinstance(exc, subprocess.TimeoutExpired) else 1
            return subprocess.CompletedProcess(args, rc, stdout='', stderr=err_txt)

        if proc.returncode != 0 and attempt == 0:
            combined = f"{proc.stderr or ''}\n{proc.stdout or ''}"
            if _GIT_TRANSIENT_LOCK_RE.search(combined):
                time.sleep(retry_delay)
                continue
        return proc
    return subprocess.CompletedProcess(args, 1, stdout='', stderr='git retry exhausted')


def _sync_local_scratch_repos(
    repos: list[tuple[str, str]],
    warnings: list[str] | None = None,
    retry_delay: float = 1.0,
) -> int:
    """Sync all local scratch checkouts from GitHub `origin/main` right before scanning so local files never lag cloud commits."""
    def _sync_one(item: tuple[str, str]) -> tuple[int, str | None]:
        full_repo, branch = item
        try:
            local_dir = _local_scratch_root(full_repo)
            if local_dir is None or not (local_dir / '.git').exists():
                return (0, None)
            # Ensure sparse-checkout is disabled if accidentally active so all data/content paths are visible
            sp = _run_git_cmd(
                ['git', '-C', str(local_dir), 'config', '--bool', 'core.sparseCheckout'],
                retry_delay=retry_delay,
            )
            if sp.stdout.strip() == 'true':
                _run_git_cmd(
                    ['git', '-C', str(local_dir), 'sparse-checkout', 'disable'],
                    timeout=60,
                    retry_delay=retry_delay,
                )
            fetch_p = _run_git_cmd(
                ['git', '-C', str(local_dir), 'fetch', 'origin', branch, '--quiet'],
                timeout=45,
                retry_delay=retry_delay,
            )
            if fetch_p.returncode != 0:
                detail = (fetch_p.stderr or fetch_p.stdout or '').strip()[:240]
                return (0, f'{full_repo}: git fetch failed (rc={fetch_p.returncode}): {detail}')
            # Fast-forward working tree when clean so glob searches see brand-new cloud files immediately
            st = _run_git_cmd(
                ['git', '-C', str(local_dir), 'status', '--porcelain'],
                retry_delay=retry_delay,
            )
            if st.returncode != 0:
                detail = (st.stderr or st.stdout or '').strip()[:240]
                return (0, f'{full_repo}: git status failed (rc={st.returncode}): {detail}')
            if not st.stdout.strip():
                ff_p = _run_git_cmd(
                    ['git', '-C', str(local_dir), 'merge', '--ff-only', f'origin/{branch}', '--quiet'],
                    timeout=30,
                    retry_delay=retry_delay,
                )
                if ff_p.returncode != 0:
                    detail = (ff_p.stderr or ff_p.stdout or '').strip()[:240]
                    return (0, f'{full_repo}: git merge --ff-only failed (rc={ff_p.returncode}): {detail}')
            return (1, None)
        except Exception as exc:
            return (0, f'{full_repo}: local checkout sync exception: {exc}')

    synced = 0
    with ThreadPoolExecutor(max_workers=10) as pool:
        for ok, warn in pool.map(_sync_one, repos):
            synced += ok
            if warn and warnings is not None:
                warnings.append(warn)
    return synced


def _get_cached_repo_file(full_repo: str, rel_path: str, ref: str = 'main') -> str:
    key = (full_repo, f'{ref}:{rel_path}')
    if key in _REPO_FILE_CACHE:
        return _REPO_FILE_CACHE[key]
    local_dir = _local_scratch_root(full_repo)
    txt = ''
    if local_dir is not None and (local_dir / '.git').exists():
        # Prefer `origin/main:<rel_path>` when ref=='main' so even a dirty local checkout reads live cloud commits!
        git_ref = 'origin/main' if ref == 'main' else ref
        gp = _run_git_cmd(
            ['git', '-C', str(local_dir), 'show', f'{git_ref}:{rel_path}'],
        )
        if gp.returncode == 0 and gp.stdout:
            txt = gp.stdout
        elif ref == 'main' and (local_dir / rel_path).is_file():
            try:
                txt = (local_dir / rel_path).read_text(encoding='utf-8', errors='ignore')
            except Exception:
                txt = ''
    if not txt:
        txt = _fetch_file_text_at_ref(full_repo, rel_path, ref)
    _REPO_FILE_CACHE[key] = txt
    return txt


def _extract_reviewer_notes_map(raw: str) -> dict[str, str]:
    notes: dict[str, str] = {}
    if not raw:
        return notes
    str_lit_re = r'(?:"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\')'
    for m in re.finditer(rf'({str_lit_re})\s*:\s*\{{([^}}]+)\}}', raw, re.S):
        key_raw = m.group(1)[1:-1]
        if not key_raw.startswith('/'):
            continue
        rt = '/' + key_raw.strip('/')
        body = m.group(2)
        nm = re.search(rf'["\']?note["\']?\s*:\s*(?:\(\s*)?((?:{str_lit_re}\s*\+?\s*)+)', body, re.S)
        if nm:
            parts = [
                (dm.group(1) if dm.group(1) is not None else dm.group(2))
                for dm in re.finditer(r'"((?:[^"\\]|\\.)*)"|\'((?:[^\'\\]|\\.)*)\'', nm.group(1))
            ]
            notes[rt] = ''.join(parts)
    for norm_key, note_val in list(notes.items()):
        segs = [s for s in norm_key.strip('/').split('/') if s]
        if len(segs) >= 2:
            leaf_key = '/' + norm_key.strip('/').split('/')[-1]
            notes.setdefault(leaf_key, note_val)
    return notes


_parse_reviewer_notes_map = _extract_reviewer_notes_map


def _get_repo_reviewer_notes(full_repo: str, ref: str = 'main', repo_root: Path | None = None) -> tuple[bool, dict[str, str]]:
    """Return `(has_wired_template_store, route_to_note_map)`."""
    store_rel = REVIEWER_NOTE_STORES.get(full_repo)
    if repo_root is not None:
        root_p = Path(repo_root)
        cands = list(dict.fromkeys(([store_rel] if store_rel else []) + ['src/data/reviewer-notes.ts', 'src/utils/reviewerNotes.ts', 'lib/reviewer-notes.ts', 'src/reviewer_notes.py']))
        for rel in cands:
            if rel and (root_p / rel).is_file():
                try:
                    raw = (root_p / rel).read_text(encoding='utf-8', errors='ignore')
                except OSError:
                    raw = ''
                return True, _extract_reviewer_notes_map(raw)
        if not store_rel:
            return False, {}
        return True, {}
    if not store_rel:
        return False, {}
    if full_repo not in _REPO_RN_CACHE:
        raw = _get_cached_repo_file(full_repo, store_rel, ref)
        _REPO_RN_CACHE[full_repo] = _extract_reviewer_notes_map(raw)
    return True, _REPO_RN_CACHE[full_repo]


def _extract_ts_slug_block(raw: str, slug: str) -> str:
    """Extract the complete entry block for `slug` from a TypeScript data file."""
    if not raw or not slug or slug not in raw:
        return ''
    m_end = re.search(rf'// mindmap-pass [^\n]*:{re.escape(slug)} END', raw)
    if m_end:
        end_idx = m_end.start()
        push_idx = raw.rfind('_entries.push(', max(0, end_idx - 150000), end_idx)
        if push_idx != -1:
            return raw[push_idx:end_idx]
    for pat in (
        rf'(?m)^[ \t]{{1,4}}["\']?slug["\']?\s*:\s*["\'](?:[^"\']*/)?{re.escape(slug)}/?["\']',
        rf'["\']?slug["\']?\s*:\s*["\'](?:[^"\']*/)?{re.escape(slug)}/?["\']',
        rf'["\']{re.escape(slug)}["\']\s*:\s*\{{',
    ):
        for m in re.finditer(pat, raw):
            blk = _extract_balanced_block(raw, m.start())
            if len(blk) > 1200 and any(k in blk for k in ('metaTitle', 'sections', 'buyingGuide', 'introText', 'comparisonTable')):
                return blk
    return ''


def _inline_imported_toolpage_fragments(
    full_repo: str,
    page_src: str,
    ref: str = 'main',
    local_dir: Path | None = None,
) -> str:
    """Inline imported `(?:src/)?data/toolPages/*.json` section fragments at their JSX render/import site."""
    if not page_src or 'toolPages/' not in page_src:
        return page_src
    out = page_src
    imp_re = re.compile(
        r'import\s+([A-Za-z_$][A-Za-z0-9_$]*)\s+from\s+["\'][^"\']*((?:src/)?data/toolPages/[A-Za-z0-9_.-]+\.json)["\']'
    )
    for m in imp_re.finditer(page_src):
        var_name, rel_json = m.group(1), m.group(2)
        frag_txt = ''
        if local_dir is not None and (local_dir / rel_json).is_file():
            try:
                frag_txt = (local_dir / rel_json).read_text(encoding='utf-8', errors='ignore')
            except Exception:
                frag_txt = ''
        if not frag_txt:
            frag_txt = _get_cached_repo_file(full_repo, rel_json, ref)
        if not frag_txt:
            continue
        # Inject near the first JSX render usage `{var_name.` inside `<section` if present, else append
        use_m = re.search(rf'<section\b[\s\S]{{0,400}}?\{{{re.escape(var_name)}\.', out)
        if use_m:
            ins_pos = use_m.start()
            out = out[:ins_pos] + f'\n{frag_txt}\n' + out[ins_pos:]
        else:
            out = out + f'\n{frag_txt}\n'
    return out


def _resolve_toolpage_route(
    full_repo: str,
    fname: str,
    slug: str,
    raw_json: str,
    commit_files: list[dict] | None = None,
    ref: str = 'main',
) -> str | None:
    """Resolve a `toolPages/*.json` slug to its real public `/tools/...` route, or None if non-page fragment.

    Prevents section/sub-object JSON files (such as `data/toolPages/local-ai-hardware-calculator-named-models.json`
    or `data/toolPages/llms-txt-generator-sections.json`, which lack top-level `metaTitle`/`h1`/`title` and have
    no standalone `pages/tools/<slug>.*` route) from being emitted as fake `/tools/<fragment>` URLs. When a real
    parent tool route exists (e.g. `/tools/local-ai-hardware-calculator`), maps to that parent route instead.
    """
    s_clean = (slug or '').strip('/')
    if not s_clean:
        return None
    if s_clean.startswith('tools/'):
        s_clean = s_clean[len('tools/'):]

    has_page_header = bool(re.search(r'(?m)^[ \t]{0,4}"(?:metaTitle|h1|title)"\s*:', raw_json or ''))
    if not has_page_header and fname:
        full_cand = _get_cached_repo_file(full_repo, fname, ref)
        if full_cand:
            has_page_header = bool(re.search(r'(?m)^[ \t]{0,4}"(?:metaTitle|h1|title)"\s*:', full_cand))
    local_dir = _local_scratch_root(full_repo)
    route_exts = ('.tsx', '.ts', '.jsx', '.js', '.astro')

    explicit_tool_slugs: set[str] | None = None
    if local_dir is not None:
        for tdir_rel in ('src/pages/tools', 'pages/tools'):
            tdir = local_dir / tdir_rel
            if tdir.is_dir():
                entries = [p.name for p in tdir.iterdir() if p.is_file()]
                has_dynamic = any(n.startswith('[') for n in entries)
                if not has_dynamic:
                    explicit_tool_slugs = {
                        Path(n).stem
                        for n in entries
                        if n.endswith(route_exts) and Path(n).stem != 'index'
                    }
                break

    if has_page_header and (explicit_tool_slugs is None or s_clean in explicit_tool_slugs):
        return f'/tools/{s_clean}'

    # Non-standalone section fragment: check if a real parent `/tools/<parent>` route owns it
    frag_leaf = Path(fname).name if fname else ''
    for cf in (commit_files or []):
        cf_name = str(cf.get('filename') or '')
        m_tp = re.match(r'^(?:src/)?pages/tools/([a-z0-9-]+)\.(?:tsx|ts|jsx|js|astro)$', cf_name)
        if not m_tp:
            continue
        parent = m_tp.group(1)
        cf_patch = str(cf.get('patch') or '')
        if s_clean == parent or s_clean.startswith(parent + '-') or (frag_leaf and frag_leaf in cf_patch):
            return f'/tools/{parent}'

    if explicit_tool_slugs:
        matches = sorted(
            (p for p in explicit_tool_slugs if s_clean == p or s_clean.startswith(p + '-')),
            key=len,
            reverse=True,
        )
        if matches:
            return f'/tools/{matches[0]}'

    m_suf = re.match(r'^([a-z0-9-]+)-(?:named-models|sections|prose|faq|faqs|content|table|tables|data)$', s_clean)
    if m_suf:
        parent_cand = m_suf.group(1)
        for cand_rel in (f'src/pages/tools/{parent_cand}.tsx', f'pages/tools/{parent_cand}.tsx', f'src/pages/tools/{parent_cand}.astro'):
            if _get_cached_repo_file(full_repo, cand_rel, ref):
                return f'/tools/{parent_cand}'

    return None


UNPUBLISHED_LOG_STATUSES = frozenset({
    'draft-checked',
    'draft',
    'held',
    'skipped',
    'rejected',
    'blocked',
    'unpublished',
    'reviewed-ready-not-live',
    'not-live',
})


def _extract_valid_log_route_and_status(rec: dict) -> tuple[str, str]:
    """Return `(route, pub_status_lower)` for a per-page proof-log record, or `('', pub_status)` if batch-summary / root."""
    rt = str(rec.get('route') or '').strip()
    pub_status = str(rec.get('publishedStatus') or rec.get('publicationStatus') or '').strip().lower()
    if not rt or rt == '/' or not rt.strip('/') or ('route' not in rec and 'scope' in rec):
        return ('', pub_status)
    return (rt, pub_status)


def _resolve_page_text(
    full_repo: str,
    route: str,
    routine: str = '',
    fallback_text: str = '',
    ref: str = 'main',
    source_file: str = '',
    allow_draft_fallback: bool = True,
    repo_root: Path | None = None,
) -> str:
    """Resolve the full content of a published route from local checkout or GitHub for 5-signal scoring."""
    clean_rt = '/' + (route or '').strip('/')
    rel_rt = clean_rt.lstrip('/')
    slug = clean_rt.split('/')[-1]
    if not slug:
        return fallback_text

    if source_file and source_file.endswith(('.ts', '.tsx')):
        if repo_root is not None and (Path(repo_root) / source_file).is_file():
            try:
                src_raw = (Path(repo_root) / source_file).read_text(encoding='utf-8', errors='ignore')
            except OSError:
                src_raw = ''
        else:
            src_raw = _get_cached_repo_file(full_repo, source_file, ref)
        src_blk = _extract_ts_slug_block(src_raw, slug)
        if src_blk:
            return src_blk

    local_dir = Path(repo_root) if repo_root is not None else _local_scratch_root(full_repo)
    if local_dir is not None:
        # 1. Check live published content files first (so post-draft enrichments take precedence)
        for pattern in (
            f'src/content/{rel_rt}.md',
            f'src/content/{rel_rt}.mdx',
            f'src/content/{rel_rt}/index.md',
            f'content/{rel_rt}.md',
            f'content/{rel_rt}/index.md',
            f'src/content/**/{slug}.md',
            f'src/content/**/{slug}.mdx',
            f'src/content/**/{slug}/index.md',
            f'content/**/{slug}.md',
            f'content/**/{slug}/index.md',
            f'data/alternatives/{slug}.json',
            f'data/alternatives/{slug}-alternatives.json',
            f'data/toolPages/{slug}.json',
            f'data/explainers/{slug}.json',
            f'templates/tool_prose/{slug}.html',
            f'src/content/**/*-{slug}.md',
            f'src/content/**/*{slug}.md',
            f'src/content/**/*-{slug}.mdx',
            f'src/content/**/*{slug}.mdx',
            f'content/**/*-{slug}.md',
            f'content/**/*{slug}.md',
        ):
            for p in sorted(local_dir.glob(pattern)):
                if p.is_file():
                    if repo_root is None:
                        txt = _get_cached_repo_file(full_repo, str(p.relative_to(local_dir)), ref)
                        if txt:
                            return txt
                    try:
                        return p.read_text(encoding='utf-8', errors='ignore')
                    except OSError:
                        continue

        # 2. Check multi-entry JSON stores
        for pattern in ('src/data/*.json', 'data/*.json'):
            for p in sorted(local_dir.glob(pattern)):
                if not p.is_file() or p.name in (
                    'ia.json', 'related.json', 'related-overrides.json', 'testing-evidence.json',
                    'tested-methods.json', 'entity-links.json', 'search-aliases.json', 'alternatives-pages.json',
                ):
                    continue
                raw = _get_cached_repo_file(full_repo, str(p.relative_to(local_dir)), ref)
                if slug not in raw:
                    continue
                try:
                    obj = json.loads(raw)
                    items = obj if isinstance(obj, list) else (
                        obj.get('pages') or obj.get('items') or (list(obj.values()) if isinstance(obj, dict) else [])
                    )
                    for it in items:
                        if isinstance(it, dict):
                            it_slug = str(it.get('slug') or it.get('route') or it.get('id') or '').strip('/')
                            if it_slug in (slug, f'{slug}-alternatives') or it_slug.endswith('/' + slug):
                                return json.dumps(it, ensure_ascii=False, indent=2)
                except Exception:
                    pass

        # 3. Check TypeScript data stores (including nested subfolder modules like src/data/autocomplete-pass/*)
        seen_ts: set[Path] = set()
        for pattern in (
            f'src/data/**/*{slug}.ts',
            f'data/**/*{slug}.ts',
            'src/data/*.ts',
            'src/data/**/*.ts',
            'data/*.ts',
            'data/**/*.ts',
            'lib/*.ts',
        ):
            for p in sorted(local_dir.glob(pattern)):
                if p in seen_ts or not p.is_file():
                    continue
                seen_ts.add(p)
                if any(part in ('node_modules', '__tests__') for part in p.parts):
                    continue
                if any(x in p.name for x in ('reviewer-notes', 'reviewerNotes', 'pricing.ts', 'site.ts', 'registry.ts', '.test.', '_test.')):
                    continue
                rel = str(p.relative_to(local_dir))
                if repo_root is not None:
                    try:
                        raw = p.read_text(encoding='utf-8', errors='ignore')
                    except OSError:
                        raw = ''
                else:
                    raw = _get_cached_repo_file(full_repo, rel, ref)
                blk = _extract_ts_slug_block(raw, slug)
                if blk:
                    return blk

        # 3b. Check custom Next.js / Astro page files (including directory index routes & App Router pages)
        page_cands = list(dict.fromkeys((
            f'src/pages/{rel_rt}.tsx',
            f'src/pages/{rel_rt}/index.tsx',
            f'src/pages/{rel_rt}.astro',
            f'src/pages/{rel_rt}/index.astro',
            f'pages/{rel_rt}.tsx',
            f'pages/{rel_rt}/index.tsx',
            f'pages/{rel_rt}.astro',
            f'pages/{rel_rt}/index.astro',
            f'app/{rel_rt}/page.tsx',
            f'src/app/{rel_rt}/page.tsx',
            f'src/pages/{slug}.tsx',
            f'src/pages/{slug}/index.tsx',
            f'src/pages/{slug}.astro',
            f'src/pages/{slug}/index.astro',
            f'pages/{slug}.tsx',
            f'pages/{slug}/index.tsx',
        )))
        for page_cand in page_cands:
            if (local_dir / page_cand).is_file():
                try:
                    page_txt = (local_dir / page_cand).read_text(encoding='utf-8', errors='ignore')
                except OSError:
                    continue
                return _inline_imported_toolpage_fragments(full_repo, page_txt, ref=ref, local_dir=local_dir)

        # 3c. Check Flask static PAGES python modules (e.g. `scripts/vr1128_best_creatine_supplements.py`)
        slug_py = slug.replace('-', '_')
        for p in sorted(local_dir.glob(f'scripts/*{slug_py}*.py')):
            if p.is_file():
                try:
                    return p.read_text(encoding='utf-8', errors='ignore')
                except OSError:
                    continue

        # 4. Fallback to local mindmap draft/page JSON
        if allow_draft_fallback:
            for pattern in (
                f'reports/mindmap-pass/**/pages/{slug}.json',
                f'reports/mindmap-pass/**/drafts/{slug}.json',
            ):
                for p in local_dir.glob(pattern):
                    if p.is_file():
                        try:
                            return p.read_text(encoding='utf-8', errors='ignore')
                        except OSError:
                            continue

    # 5. Remote GitHub lookup for sparse/remote-only repos
    if full_repo == 'jht243/metabolic_journal':
        slug_py = slug.replace('-', '_')
        gen_txt = _get_cached_repo_file(full_repo, 'scripts/generate_seo_pages.py', ref)
        if gen_txt:
            m_mod = re.search(rf'from\s+scripts\.([a-z0-9_]*{re.escape(slug_py)}[a-z0-9_]*)\s+import', gen_txt)
            if m_mod:
                py_txt = _get_cached_repo_file(full_repo, f'scripts/{m_mod.group(1)}.py', ref)
                if py_txt:
                    return py_txt
    if 'alternatives' in slug and full_repo == 'jht243/the_bot_scout':
        raw = _get_cached_repo_file(full_repo, 'src/data/alternativesDaily.json', ref)
        if raw:
            try:
                obj = json.loads(raw)
                items = obj if isinstance(obj, list) else (obj.get('pages') or obj.get('items') or list(obj.values()))
                for it in items:
                    if isinstance(it, dict) and slug in str(it.get('slug') or it.get('route') or ''):
                        return json.dumps(it, ensure_ascii=False, indent=2)
            except Exception:
                pass

    # Try deriving draft path from routine brief path (e.g. `reports/mindmap-pass/<run>/brief.txt`)
    cand_paths = []
    if allow_draft_fallback and routine and 'reports/mindmap-pass/' in routine:
        run_base = routine.rsplit('/', 1)[0]
        if run_base.endswith('/research'):
            run_base = run_base.rsplit('/', 1)[0]
        cand_paths.append(f'{run_base}/drafts/{slug}.json')
        if routine.endswith('-brief.md'):
            cand_paths.append(routine[:-len('-brief.md')] + f'-run/drafts/{slug}.json')
    cand_paths.extend([
        f'src/content/guides/{slug}.md',
        f'data/alternatives/{slug}.json',
        f'data/toolPages/{slug}.json',
        f'src/pages/{rel_rt}.tsx',
        f'src/pages/{rel_rt}/index.tsx',
        f'src/pages/{rel_rt}.astro',
        f'src/pages/{rel_rt}/index.astro',
        f'pages/{rel_rt}.tsx',
        f'pages/{rel_rt}/index.tsx',
    ])
    for cp in dict.fromkeys(cand_paths):
        txt = _get_cached_repo_file(full_repo, cp, ref)
        if txt:
            if cp.endswith(('.tsx', '.astro')):
                return _inline_imported_toolpage_fragments(full_repo, txt, ref=ref, local_dir=local_dir)
            return txt

    return fallback_text


def _fetch_route_text_for_quality(full_repo: str, route: str, ref: str = 'main') -> str:
    """Resolve live published route text on `ref`, excluding `reports/` draft scratch files."""
    return _resolve_page_text(
        full_repo,
        route,
        routine='',
        fallback_text='',
        ref=ref,
        allow_draft_fallback=False,
    )


def _extract_opening_paragraph(text: str) -> str:
    """Extract the opening paragraph under the H1 across JSON, TS, Markdown, or HTML page formats."""
    raw = (text or '').strip()
    if not raw:
        return ''

    # 0. Check YAML frontmatter `introText:` block scalars / list items BEFORE stripping frontmatter
    fm_m = re.match(r'\A---\n(.*?)\n---\n', raw, flags=re.S)
    if fm_m:
        fm_body = fm_m.group(1)
        m_yaml_intro = re.search(
            r'(?m)^introText:\s*\n(?:\s*-\s*(?:\|-?|>)?\s*\n((?:[ \t]{2,}[^\n]+\n?)+)|\s*-\s*["\']?([^\n"\']{30,})["\']?)',
            fm_body,
        )
        if m_yaml_intro:
            y_para = (m_yaml_intro.group(1) or m_yaml_intro.group(2) or '').strip()
            y_clean = re.sub(r'\s+', ' ', y_para)
            if len(y_clean) > 30:
                return y_clean

    # 1. Try JSON / TS fields (`introText`, `introHtml`, `intro`, `opening`, `howItWorks`, `summary`, `dek`)
    for field in ('introText', 'introHtml', 'intro', 'opening', 'howItWorks', 'summary', 'dek', 'subtitle', 'cardBlurb'):
        m_arr = re.search(rf'["\']?{field}["\']?\s*:\s*\[\s*(["\'])((?:(?!\1)[^\\]|\\.)+)\1', raw, re.S)
        if m_arr:
            cand = re.sub(r'<[^>]+>', ' ', m_arr.group(2)).strip()
            if len(cand) > 30:
                return cand
        m_str = re.search(rf'["\']?{field}["\']?\s*:\s*(["\'])((?:(?!\1)[^\\]|\\.)+)\1', raw, re.S)
        if m_str:
            cand = re.sub(r'<[^>]+>', ' ', m_str.group(2)).strip()
            if len(cand) > 30:
                return cand

    # 1b. Try JSX / HTML opening `<p>` paragraph before falling back to generic `content` arrays
    if '<p' in raw:
        m_jsx_p = re.search(r'<p\b[^>]*>([\s\S]{40,1600}?)</p>', raw, re.I)
        if m_jsx_p:
            cand_p = re.sub(r'\{["\']\s*["\']\}', ' ', m_jsx_p.group(1))
            cand_p = re.sub(r'<[^>]+>', ' ', cand_p)
            cand_p = re.sub(r'\s+', ' ', cand_p).strip()
            if len(cand_p) > 30:
                return cand_p

    # 2. Try first paragraph inside `sections[0]` (`content` or `paragraphs` or `body` or `html`)
    for sec_field in ('content', 'paragraphs', 'body', 'html'):
        m_sec = re.search(rf'["\']?{sec_field}["\']?\s*:\s*\[?\s*["\']((?:[^"\'\\]|\\.){{40,800}})', raw, re.S)
        if m_sec:
            return re.sub(r'<[^>]+>', ' ', m_sec.group(1))

    # 3. Markdown: strip YAML frontmatter and H1, take first substantive paragraph
    md = re.sub(r'\A---\n.*?\n---\n', '', raw, flags=re.S)
    paras = []
    for blk in re.split(r'\n\s*\n', md):
        b = blk.strip()
        if not b or b.startswith(('#', '|', 'import ', 'export ', '//', '/*')):
            continue
        b_clean = re.sub(r'<[^>]+>', ' ', b).strip()
        if len(b_clean.split()) >= 8:
            paras.append(b_clean)
            if len(paras) >= 2:
                break
    return ' '.join(paras[:2]) if paras else raw[:600]


def _estimate_analysis_words_and_offset(text: str) -> tuple[int, int, float, bool]:
    """Return `(total_body_words, original_analysis_words, first_proof_offset_pct, has_multi_scenario_breakdown)`."""
    raw = text or ''
    if not raw.strip():
        return (0, 0, 100.0, False)

    # Strip boilerplate taglines AND YAML frontmatter metadata before measuring body proof offset/words
    raw_body = re.sub(r'\A---\n.*?\n---\n', '', raw, flags=re.S)
    cleaned = GENERIC_TAGLINE_RE.sub(' ', raw_body)
    plain = re.sub(r'<[^>]+>', ' ', cleaned)
    total_words = max(len(re.findall(r'\b[A-Za-z0-9][A-Za-z0-9\'-]*\b', plain)), 1)

    # Check structured multi-scenario breakdown:
    # - `scenarioTable`, `sections[].table`, HTML `<table>`, or Markdown pipe table `| ... |`
    #   paired with scenario/cost/tier/workload numbers, OR >=2 modeled scenario paragraphs/bullets
    has_structured_table = bool(
        re.search(r'["\']?(?:scenarioTable|table)["\']?\s*:\s*\{', cleaned)
        or re.search(r'<table\b[\s\S]*?<tr[\s\S]*?<tr', cleaned, re.I)
        or re.search(r'\|\s*:?-{2,}:?\s*\|', cleaned)
    )
    has_scenario_tiers = bool(
        re.search(r'\b(?:three|3|two|4|four)\s+(?:standardized\s+|common\s+|household\s+|buyer\s+|learner\s+|user\s+|investor\s+|borrowing\s+|personal-loan\s+)?(?:scenarios?|profiles?|horizons?|workloads?|tiers?|budgets?)\b', cleaned, re.I)
        or len(re.findall(r'\bscenario\s*[123a-c]\b|\b(?:light|standard|heavy|solo|small\s+team|mid-size|enterprise|64gb|128gb|512gb)\b', cleaned, re.I)) >= 3
    )
    has_multi_scenario = (has_structured_table and (has_scenario_tiers or bool(SUBSTANTIVE_MATH_RE.search(cleaned)))) or (
        has_scenario_tiers and bool(SUBSTANTIVE_MATH_RE.search(cleaned))
    )

    # Locate first substantive proof offset percentage in `cleaned`
    first_pos = len(cleaned)
    table_rx = re.compile(r'["\']?(?:scenarioTable|table)["\']?\s*:\s*\{|<table\b', re.I)
    for rx in (SUBSTANTIVE_MATH_RE, SUBSTANTIVE_LIVE_OR_TEST_RE, SUBSTANTIVE_OPERATOR_RE, table_rx):
        m = rx.search(cleaned)
        if m and m.start() < first_pos:
            first_pos = m.start()
    offset_pct = round((first_pos / max(len(cleaned), 1)) * 100.0, 1) if first_pos < len(cleaned) else 100.0

    # Measure original analysis word volume across chunks/paragraphs/sections carrying modeling, testing,
    # operator experience, scenario tables, counterexamples, and decision takeaways/verdicts
    analysis_chunks: list[str] = []
    # Split by H2 sections first if Markdown headings exist; for JSON/TS section arrays split on `},\n {` so
    # multi-paragraph proof sections + their structured `table` stay together as one coherent section!
    if re.search(r'(?m)^##\s+', cleaned):
        segments = re.split(r'(?m)(?=^##\s+)', cleaned)
    elif re.search(r'["\']?(?:sections|buyingGuide)["\']?\s*:\s*\[', cleaned):
        segments = re.split(r'\}\s*,\s*\{', cleaned)
    else:
        segments = re.split(r'\n\s*\n|(?:\"\s*,\s*\")|(?:\},\s*\{)', cleaned)
    analysis_cue_re = re.compile(
        r'in\s+our\s+(?:internal\s+)?(?:cost|scenario|specification|sizer|packing|fleet-readiness|procurement|site-readiness|workload|token|tco|break-even|testing|modeling|analysis|calculation|comparison|evaluation|breakdown)|'
        r'we\s+(?:modeled|calculated|tested)|worked\s+cost\s+example|scenariotable|'
        r'(?:across|comparing)\s+(?:three|3)\s+(?:standardized\s+|common\s+|travel\s+|carry-on\s+|workload\s+|procurement\s+|site-readiness\s+|deployment\s+|buyer\s+|observing\s+)?(?:scenarios?|workloads?|profiles?)|'
        r'(?:buyer|procurement|operator)\s+(?:verification|readiness)\s+checklist|'
        r'break-even|breaks\s+even|counterexample|what\s+would\s+change\s+our|when\s+[^\n.]{2,50}\s+is\s+(?:still\s+)?the\s+better|'
        r'who\s+this\s+is\s+not\s+for|who\s+should\s+skip|our\s+takeaway|verdict|recommendation\s+flips|walk\s+away|'
        r'working\s+with\s+(?:over\s+\d+|a\s+|an\s+|several\s+|multiple\s+)|'
        r'based\s+on\s+our\s+work\s+(?:with|optimizing|across)|'
        r'calculated\s+from\s+|modeled\s+from\s+|amortized\s+across\s+|'
        r'10-page\s+pdfs?|30-minute\s+meetings?|8-hour\s+workdays?|'
        r'scenario\s*[123a-c]\b',
        re.I,
    )
    for seg in segments:
        if analysis_cue_re.search(seg) or COUNTEREXAMPLE_RE.search(seg):
            seg_plain = re.sub(r'<[^>]+>', ' ', seg)
            analysis_chunks.append(seg_plain)

    analysis_words = len(re.findall(r'\b[A-Za-z0-9][A-Za-z0-9\'-]*\b', ' '.join(analysis_chunks)))
    return (total_words, analysis_words, offset_pct, has_multi_scenario)


def _check_matching_calculator(full_repo: str, route: str, text: str) -> tuple[bool, list[str], bool]:
    """Signal 5: Check if the site hosts a calculator/tool matching the page topic and whether the article calls it out.

    Returns `(passed_signal5, matching_tools_available, is_self_calculator)`.
    """
    clean_rt = '/' + (route or '').strip('/')
    low_rt = clean_rt.lower()
    if any(k in low_rt for k in ('calculator', '-tool', '/tools/', '-checker', '-generator', '-finder', '-tracker', '-assessment')):
        return (True, [], True)

    tools = FLEET_CALCULATORS.get(full_repo) or []
    if not tools:
        return (True, [], False)

    hay_head = (clean_rt + ' ' + (text or '')[:1500]).lower()
    full_low = (text or '').lower()

    matched_tools: list[str] = []
    called_out_any = False
    topic_matched = False
    topic_called_out = False
    for tool_route, keywords, min_hits in tools:
        hit_words = [kw for kw in keywords if re.search(rf'\b{re.escape(kw)}\b', hay_head)]
        if len(hit_words) >= min_hits:
            matched_tools.append(tool_route)
            tool_slug = tool_route.strip('/').split('/')[-1].lower()
            called_out = tool_route.lower().rstrip('/') in full_low or bool(tool_slug and tool_slug in full_low)
            called_out_any = called_out_any or called_out
            if any(kw.lower() != tool_slug for kw in hit_words):
                topic_matched = True
                topic_called_out = topic_called_out or called_out

    if not matched_tools:
        return (True, [], False)
    # A tool matched only by its own name (`/budget` on the word "budget") calls itself out, so it
    # can never excuse a page from calling out the calculator its topic requires.
    return (topic_called_out if topic_matched else called_out_any, matched_tools, False)


def evaluate_page_quality(ev: dict, full_repo: str, page_text: str = '', ref: str = 'main', repo_root: Path | None = None) -> dict:
    """Evaluate all 5 Quality Signals on a single page event and populate `qualityTier` + `qualityFlags`."""
    route = str(ev.get('route') or '')
    clean_rt = '/' + route.strip('/')
    routine = str(ev.get('routine') or '')
    base_url = CANONICAL_SITE_INFO.get(full_repo, (ev.get('site') or full_repo.split('/')[-1], f"https://{ev.get('site') or full_repo.split('/')[-1]}"))[1]
    ev['site'] = CANONICAL_SITE_INFO.get(full_repo, (ev.get('site') or full_repo.split('/')[-1], base_url))[0]
    ev['url'] = f'{base_url}{clean_rt}'

    text = page_text or _resolve_page_text(full_repo, clean_rt, routine=routine, ref=ref, repo_root=repo_root)

    # Check Signal 1 first (Substantive Proof vs Generic Tagline Loophole)
    fallback_types = [t for t in (ev.get('proofTypesUsed') or []) if t != 'interactive_tool_or_calculator']
    has_substantive_proof, substantive_types, had_tagline = _has_substantive_internal_proof(text) if text else (
        bool(ev.get('usedInternalProof') and (fallback_types or not ev.get('proofTypesUsed'))),
        fallback_types,
        False,
    )

    # Guardrail 2: Valid Exemptions
    if _is_genuinely_exempt(ev, full_repo):
        ev['legitimateExemption'] = True
        ev['qualityTier'] = 'exempt'
        ev['qualityFlags'] = []
        ev['qualitySignals'] = {
            'exempt': True,
            'qualityScorePct': 100,
        }
        return ev

    ev['legitimateExemption'] = False
    flags: list[str] = []

    # Signal 1: Close Generic Tagline Loophole
    if not has_substantive_proof:
        ev['usedInternalProof'] = False
        ev['proofTypesUsed'] = []
        if had_tagline:
            flags.append('tagline-only proof')
            ev['whyNotUsed'] = 'Generic boilerplate tagline ("At Layer3Labs, we build..." / "In our review of primary docs...") without backing scenario math, sandbox test, operator benchmark, or survey data (N >= 25).'
        else:
            flags.append('no internal proof')
    else:
        ev['usedInternalProof'] = True
        if substantive_types:
            ev['proofTypesUsed'] = substantive_types

    # Signal 2: Depth & Volume Check (150-250+ word analysis block + multi-scenario breakdown + counterexample)
    total_words, analysis_words, proof_offset_pct, has_multi_scenario = _estimate_analysis_words_and_offset(text)
    analysis_pct = round((analysis_words / max(total_words, 1)) * 100.0, 1)
    has_depth_150w = analysis_words >= 150
    has_counterexample = bool(COUNTEREXAMPLE_RE.search(text or ''))

    if has_substantive_proof:
        if not has_depth_150w:
            flags.append('shallow original analysis (<150w)')
        if not has_multi_scenario:
            flags.append('missing multi-scenario breakdown')
        if not has_counterexample:
            flags.append('missing counterexample')

    # Signal 3: Above-the-Fold Placement Check (Paragraph 1 Numeric Hook + Top-Half Proof)
    opening_para = _extract_opening_paragraph(text)
    opening_clean = re.sub(r'\b202[4-8]\b', '', opening_para)
    has_p1_hook = bool(P1_CONCRETE_NUMBER_RE.search(opening_clean))
    has_top_half_proof = proof_offset_pct <= 55.0

    if has_substantive_proof:
        if not has_p1_hook:
            flags.append('missing Paragraph 1 numeric hook')
        if not has_top_half_proof:
            if proof_offset_pct >= 75.0:
                flags.append('proof buried in bottom 25%')
            else:
                flags.append('proof buried in bottom 50%')

    # Signal 4: Publisher's Take / Reviewer Note Quality & Visibility
    # Physician-reviewed medical/psychedelic sites intentionally omit ReviewerNote quotes (`REVIEWER_NOTES = {}`)
    if full_repo in MEDICAL_NO_QUOTE_SITES:
        rn_status = 'medical_quote_exempt'
        rn_is_strong = True
        wired_note = None
        has_wired_store = True
    else:
        has_wired_store, rn_map = _get_repo_reviewer_notes(full_repo, ref=ref, repo_root=repo_root)
        wired_note = rn_map.get(clean_rt)
        if wired_note is None and '/' in clean_rt.lstrip('/'):
            leaf_rt = '/' + clean_rt.strip('/').split('/')[-1]
            wired_note = rn_map.get(leaf_rt)
        has_backend_unwired_note = bool(
            not wired_note
            and text
            and re.search(r'["\']?(?:reviewerNote|publishersTake|editorNote|editorsNote)["\']?\s*:\s*\{', text)
        )
        rn_status = 'missing'
        rn_is_strong = False
        if wired_note and has_wired_store:
            # Honor flexible Publisher's Take / Editor's Note standard: NEVER require numbers or narrow phrase triggers;
            # only flag notes that restate vendor boilerplate verbatim or are too short (<14 words) to offer real guidance.
            if WEAK_PRICING_RESTATEMENT_NOTE_RE.search(wired_note) or len(wired_note.split()) < 14:
                rn_status = 'generic'
                flags.append("generic Publisher's Take")
            else:
                rn_status = 'strong_and_wired'
                rn_is_strong = True
        elif has_backend_unwired_note:
            rn_status = 'unwired_in_backend'
            flags.append("Publisher's Take unwired in backend data")
        else:
            rn_status = 'missing'
            flags.append("missing Publisher's Take")

    # Signal 5: Matching Interactive Tool / Calculator Check
    calc_passed, matching_calcs, is_self_calc = _check_matching_calculator(full_repo, clean_rt, text)
    if not calc_passed:
        flags.append('missed matching calculator')

    # Compute overall 0-100 quality score and qualityTier
    if not has_substantive_proof:
        score = 0
        tier = 'empty'
    else:
        score = 20  # Signal 1 passed
        if has_depth_150w:
            score += 10
        if has_multi_scenario:
            score += 10
        if has_counterexample:
            score += 5
        if has_p1_hook:
            score += 10
        if has_top_half_proof:
            score += 10
        if rn_is_strong:
            score += 20
        elif rn_status == 'generic':
            score += 10
        if calc_passed:
            score += 15
        tier = 'strong' if score >= 90 else 'thin'

    ev['qualityTier'] = tier
    ev['qualityFlags'] = flags
    ev['qualitySignals'] = {
        'signal1_substantiveProof': {
            'passed': has_substantive_proof,
            'hadGenericTagline': had_tagline,
            'proofTypes': substantive_types,
        },
        'signal2_depthAndVolume': {
            'passed': has_depth_150w and has_multi_scenario and has_counterexample,
            'totalBodyWords': total_words,
            'originalAnalysisWords': analysis_words,
            'originalAnalysisPct': analysis_pct,
            'hasMultiScenarioBreakdown': has_multi_scenario,
            'hasCounterexample': has_counterexample,
        },
        'signal3_aboveTheFold': {
            'passed': has_p1_hook and has_top_half_proof,
            'hasParagraph1NumericHook': has_p1_hook,
            'hasTopHalfProof': has_top_half_proof,
            'firstProofOffsetPct': proof_offset_pct,
        },
        'signal4_publishersTake': {
            'passed': rn_is_strong,
            'status': rn_status,
            'wiredToTemplate': bool(wired_note and has_wired_store),
        },
        'signal5_matchingCalculator': {
            'passed': calc_passed,
            'isCalculatorPage': is_self_calc,
            'matchingCalculatorsAvailable': matching_calcs,
        },
        'qualityScorePct': score,
    }
    return ev


def _scan_repo_window(item: tuple[str, str], since_iso: str) -> list[dict]:
    full_repo, branch = item
    if full_repo in EXCLUDED_CLIENT_REPOS:
        return []

    chk = subprocess.run(
        ['gh', 'api', f'repos/{full_repo}/contents/.claude/tools/mindmap-gates.py?ref={branch}', '--jq', '.sha'],
        capture_output=True,
        text=True,
    )
    if chk.returncode != 0 or not chk.stdout.strip():
        return []

    commits_proc = subprocess.run(
        ['gh', 'api', f'repos/{full_repo}/commits?sha={branch}&since={since_iso}&per_page=20'],
        capture_output=True,
        text=True,
    )
    if commits_proc.returncode != 0 or not commits_proc.stdout.strip():
        return []

    try:
        commits = json.loads(commits_proc.stdout)
    except Exception:
        return []

    events: list[dict] = []
    emitted_by_route_key: dict[str, int] = {}
    carryover_by_key: dict[str, dict] = {}
    cutoff_dt = dt.datetime.fromisoformat(since_iso.replace('Z', '+00:00'))
    carryover_cutoff_dt = cutoff_dt - dt.timedelta(hours=24)

    def _upsert_event(rec: dict, rkeys: list[str], page_text: str = '', ref: str = branch) -> None:
        scored = evaluate_page_quality(dict(rec), full_repo, page_text=page_text, ref=branch)
        new_rank = (
            int((scored.get('qualitySignals') or {}).get('qualityScorePct') or 0),
            1 if scored.get('usedInternalProof') else 0,
        )
        existing_idx = next((emitted_by_route_key[rk] for rk in rkeys if rk in emitted_by_route_key), None)
        if existing_idx is not None:
            prev = events[existing_idx]
            prev_rank = (
                int((prev.get('qualitySignals') or {}).get('qualityScorePct') or 0),
                1 if prev.get('usedInternalProof') else 0,
            )
            if new_rank >= prev_rank:
                events[existing_idx] = scored
        else:
            idx = len(events)
            events.append(scored)
            for rk in rkeys:
                emitted_by_route_key[rk] = idx
        for rk in rkeys:
            prev_c = carryover_by_key.get(rk)
            prev_c_rank = (
                int(((prev_c or {}).get('qualitySignals') or {}).get('qualityScorePct') or 0),
                1 if (prev_c or {}).get('usedInternalProof') else 0,
            )
            if prev_c is None or new_rank >= prev_c_rank:
                carryover_by_key[rk] = scored

    # 0. Read committed `reports/internal-proof-log.jsonl` directly
    raw_log = _fetch_file_text_at_ref(full_repo, 'reports/internal-proof-log.jsonl', branch)
    if raw_log:
        for ln in raw_log.splitlines():
            if not ln.strip():
                continue
            try:
                raw_rec = json.loads(ln)
                rt, pub_status = _extract_valid_log_route_and_status(raw_rec)
                if not rt:
                    continue
                rec = _normalize_logged_exemption(raw_rec, full_repo)
                ts_s = str(rec.get('timestamp') or rec.get('ts') or '')
                if not ts_s:
                    continue
                rec_dt = dt.datetime.fromisoformat(ts_s.replace('Z', '+00:00'))
                if rec_dt < carryover_cutoff_dt:
                    continue
                live_route_text = ''
                if pub_status in UNPUBLISHED_LOG_STATUSES:
                    live_route_text = _fetch_route_text_for_quality(full_repo, rt, ref=branch).strip()
                    if not live_route_text:
                        continue
                rkeys = _route_keys_for_filename_or_route(rt)
                if rec_dt >= cutoff_dt:
                    _upsert_event(rec, rkeys, page_text=live_route_text, ref=branch)
                else:
                    scored_carry = evaluate_page_quality(dict(rec), full_repo, page_text=live_route_text, ref=branch)
                    for rk in rkeys:
                        prev = carryover_by_key.get(rk)
                        if prev is None or scored_carry.get('usedInternalProof') or not prev.get('usedInternalProof'):
                            carryover_by_key[rk] = scored_carry
            except Exception:
                pass

    # Process commits oldest-first so initial page creation in commit N carries forward to polish commit N+1
    for c in reversed(commits):
        sha = c.get('sha', '')
        msg = ((c.get('commit') or {}).get('message') or '').splitlines()[0]
        committed_at = ((c.get('commit') or {}).get('committer') or {}).get('date') or ''
        msg_low = msg.lower()
        if any(p in msg_low for p in SKIP_MSG_PATTERNS) or msg_low.startswith(SKIP_MSG_PREFIXES):
            continue

        detail_proc = subprocess.run(
            ['gh', 'api', f'repos/{full_repo}/commits/{sha}'],
            capture_output=True,
            text=True,
        )
        if detail_proc.returncode != 0:
            continue
        try:
            detail = json.loads(detail_proc.stdout)
        except Exception:
            continue

        files = detail.get('files') or []
        proof_log_patch = next((f.get('patch', '') for f in files if f.get('filename') == 'reports/internal-proof-log.jsonl'), '')
        parsed_from_log = False
        if proof_log_patch:
            for ln in proof_log_patch.splitlines():
                if ln.startswith('+') and not ln.startswith('+++'):
                    try:
                        raw_rec = json.loads(ln[1:])
                        rt, pub_status = _extract_valid_log_route_and_status(raw_rec)
                        if not rt:
                            continue
                        rec = _normalize_logged_exemption(raw_rec, full_repo)
                        live_route_text = ''
                        if pub_status in UNPUBLISHED_LOG_STATUSES:
                            live_route_text = _fetch_route_text_for_quality(full_repo, rt, ref=branch).strip()
                            if not live_route_text:
                                continue
                        rec['commitSha'] = sha[:10]
                        rkeys = _route_keys_for_filename_or_route(rt)
                        _upsert_event(rec, rkeys, page_text=live_route_text, ref=sha or branch)
                        parsed_from_log = True
                    except Exception:
                        pass
        if parsed_from_log:
            continue

        content_files = [f for f in files if CONTENT_PATH_RE.match(f.get('filename', ''))]
        if not content_files:
            continue
        pool_presented = any('pool-receipt.json' in f.get('filename', '') for f in files)
        routine = _infer_routine_from_message(msg)
        is_reg = full_repo in REGULATED_SITES and not (full_repo == 'jht243/modernwallet' and routine == 'alternatives-daily')

        commit_events: list[tuple[dict, str]] = []
        had_concrete_slug = False
        for cf in content_files:
            fname = cf.get('filename', '')
            patch_added = '\n'.join(
                ln[1:] for ln in (cf.get('patch') or '').splitlines() if ln.startswith('+') and not ln.startswith('+++')
            )
            if len(patch_added.strip()) < 250:
                continue
            full_txt = ''
            has_internal, detected_types, _ = _has_substantive_internal_proof(patch_added)
            if (not has_internal or cf.get('status') == 'modified') and fname.endswith(('.md', '.mdx', '.json')):
                full_txt = _get_cached_repo_file(full_repo, fname, branch or sha)
                if full_txt:
                    has_internal, detected_types, _ = _has_substantive_internal_proof(full_txt)

            is_single_page_json = bool(
                re.match(r'^(?:src/)?data/(?:alternatives|explainers|toolPages)/[^/]+\.json$', fname)
            )
            if fname.endswith(('.ts', '.tsx')) or is_single_page_json:
                # Extract ONLY top-level record slugs (`indent <= 4`), never nested `alternatives[].slug` or `relatedLinks` slugs
                slugs = list(dict.fromkeys(re.findall(r'(?m)^[ \t]{0,4}"?slug"?\s*:\s*["\']([a-z0-9/-]+)["\']', patch_added)))
            else:
                slugs = list(dict.fromkeys(re.findall(r'"?slug"?\s*:\s*["\']([a-z0-9/-]+)["\']', patch_added)))
            if not slugs and (
                fname.endswith(('.md', '.mdx'))
                or is_single_page_json
            ):
                slugs = [_slug_for_content_file(fname)]
            if not slugs:
                continue
            had_concrete_slug = True
            routes = []
            mapped_parent_routes: set[str] = set()
            for s in slugs:
                s_clean = s.lstrip('/')
                if 'toolPages/' in fname:
                    tp_rt = _resolve_toolpage_route(
                        full_repo,
                        fname,
                        s_clean,
                        full_txt or patch_added,
                        commit_files=files,
                        ref=branch or sha,
                    )
                    if not tp_rt:
                        continue
                    if tp_rt != f'/tools/{s_clean.removeprefix("tools/")}':
                        mapped_parent_routes.add(tp_rt)
                    routes.append(tp_rt)
                    continue
                if '/' not in s_clean:
                    if 'data/alternatives' in fname or (routine == 'alternatives-daily' and full_repo in ('jht243/modernwallet', 'jht243/banthebots', 'jht243/vet_tools')):
                        s_clean = f'alternatives/{s_clean}'
                    elif 'gear-deep-dives' in fname or 'gear-reviews' in fname:
                        s_clean = f'gear/reviews/{s_clean}'
                    elif 'gear-roundups' in fname:
                        s_clean = f'gear/{s_clean}'
                    elif 'data/comparisons' in fname:
                        s_clean = f'comparisons/{s_clean}'
                    elif 'data/guides' in fname:
                        s_clean = f'guides/{s_clean}'
                    elif 'explainers/' in fname:
                        s_clean = f'explainers/{s_clean}'
                routes.append(f'/{s_clean}')
            routes = list(dict.fromkeys(routes))
            is_bio_file = routine == 'people-radar' or bool(BIOGRAPHY_PATH_RE.search(fname))

            for route in routes:
                is_bio = is_bio_file or bool(BIOGRAPHY_PATH_RE.search(route))
                is_exempt = is_reg or is_bio
                rkeys = _route_keys_for_filename_or_route(route)
                if any(rk in emitted_by_route_key for rk in rkeys):
                    continue
                route_txt = full_txt or patch_added
                route_has_internal = has_internal
                route_detected_types = detected_types
                # A planning list only names pages: grade the published page itself, not its list entry.
                if fname.endswith(('.ts', '.tsx')) or route in mapped_parent_routes or Path(fname).name == 'page-plan.json':
                    resolved_ts = _resolve_page_text(
                        full_repo,
                        route,
                        routine=routine,
                        fallback_text=route_txt,
                        ref=branch or sha,
                        source_file=fname if fname.endswith(('.ts', '.tsx')) else '',
                    )
                    if resolved_ts:
                        route_txt = resolved_ts
                        route_has_internal, route_detected_types, _ = _has_substantive_internal_proof(route_txt)
                carried = next((carryover_by_key[rk] for rk in rkeys if rk in carryover_by_key), None)
                if carried is not None:
                    ev_copy = dict(carried)
                    ev_copy['commitSha'] = sha[:10]
                    ev_copy['timestamp'] = committed_at or ev_copy.get('timestamp')
                    _upsert_event(ev_copy, rkeys, page_text=route_txt, ref=sha or branch)
                    continue

                why_not = None
                if not route_has_internal:
                    if is_bio:
                        why_not = 'Valid exemption: public-figure biographical profile/update.'
                    elif is_reg:
                        why_not = 'Valid domain exemption: regulated medical/psychedelic/legal/policy publication.'
                    elif pool_presented:
                        why_not = 'Pool was presented in prompt artifacts, but draft published using external primary sources only.'
                    else:
                        why_not = 'Published without pool receipt (routine ran prior to pool rollout or bypassed write-packet builder).'

                ev = {
                    'timestamp': committed_at,
                    'site': CANONICAL_SITE_INFO.get(full_repo, (full_repo.split('/')[-1], ''))[0],
                    'repoFull': full_repo,
                    'commitSha': sha[:10],
                    'routine': routine,
                    'route': route,
                    'pageCategory': (
                        'public-figure-biography'
                        if is_bio
                        else ('regulated-domain' if is_reg else 'content-publish')
                    ),
                    'usedInternalProof': route_has_internal,
                    'proofTypesUsed': route_detected_types if route_has_internal else [],
                    'poolPresented': pool_presented,
                    'legitimateExemption': is_exempt,
                    'whyNotUsed': why_not,
                    'publishedStatus': 'published',
                }
                commit_events.append((ev, route_txt))

        if had_concrete_slug or any(str(ev.get('route') or '').startswith('/') for ev, _ in commit_events):
            commit_events = [(ev, txt) for ev, txt in commit_events if str(ev.get('route') or '').startswith('/')]
        for ev, txt in commit_events:
            rkeys = _route_keys_for_filename_or_route(str(ev.get('route') or ''))
            if any(rk in emitted_by_route_key for rk in rkeys):
                continue
            _upsert_event(ev, rkeys, page_text=txt, ref=sha or branch)
    return events


def format_ceo_summary(report: dict) -> str:
    """Render the concise Daily CEO Summary markdown from a `run_monitor` report dict."""
    sc = report.get('fleetScorecard') or {}
    total = sc.get('totalNewPages', 0)
    strong = sc.get('strongPages', 0)
    thin = sc.get('thinPages', 0)
    empty = sc.get('emptyPages', 0)
    exempt = sc.get('exemptPages', 0)

    lines = [
        f"# Fleet Daily Internal-Proof Presence + Quality Monitor (Last {report.get('windowHours', 24):.0f}h)",
        f"**Checked At:** `{report.get('checkedAt')}` · **Owned Fleet Sites Scanned:** `{report.get('fleetReposScanned')}` · **Guardrails:** Client repos excluded (`0` touched), zero-block observational mode active.",
        '',
        '## 1. Overall Fleet Scorecard',
        '| Metric | Count | Share of Total | Standard / Action |',
        '|---|---:|---:|---|',
        f'| **Total New Pages** | **{total}** | **100.0%** | Across {len(report.get("siteBreakdown") or {})} active owned fleet sites in last {report.get("windowHours", 24):.0f}h |',
        f'| **Strong (`strong`)** | **{strong}** | **{(strong / max(total, 1)) * 100:.1f}%** | Passed 90%+ 5-signal quality standard (substantive math/proof, 150w+ depth, above-the-fold, wired Publisher\'s Take, matching tool) |',
        f'| **Published-But-Thin (`thin`)** | **{thin}** | **{(thin / max(total, 1)) * 100:.1f}%** | Passed Zero-Block rule with real proof, but missed 1+ quality signals (needs refresh/routine tuning) |',
        f'| **Empty / Bypassed (`empty`)** | **{empty}** | **{(empty / max(total, 1)) * 100:.1f}%** | Tagline-only boilerplate false positives or published without substantive internal proof |',
        f'| **Valid Exemptions (`exempt`)** | **{exempt}** | **{(exempt / max(total, 1)) * 100:.1f}%** | Regulated medical/psychedelic/legal/policy explainers, fixed launch schedules, or public-figure biographies |',
        '',
        '## 2. Routine & Site Hotspots (Last 24h)',
        '### By Routine',
        '| Routine | Total | Strong | Thin | Empty | Exempt | #1 Recurring Quality Gap |',
        '|---|---:|---:|---:|---:|---:|---|',
    ]
    for rh in (report.get('routineHotspots') or []):
        lines.append(
            f"| `{rh['routine']}` | {rh['totalPublished']} | {rh['strong']} | {rh['thin']} | {rh['empty']} | {rh['exempt']} | {rh['topReason']} |"
        )

    lines.extend([
        '',
        '### By Site',
        '| Owned Fleet Site | Total | Strong | Thin | Empty | Exempt | #1 Recurring Quality Gap |',
        '|---|---:|---:|---:|---:|---:|---|',
    ])
    for sh in (report.get('siteHotspots') or []):
        lines.append(
            f"| `{sh['site']}` | {sh['totalPublished']} | {sh['strong']} | {sh['thin']} | {sh['empty']} | {sh['exempt']} | {sh['topReason']} |"
        )

    lines.extend([
        '',
        '## 3. Top Action List (Exact URLs Queued for Quick Quality Upgrade)',
    ])
    for idx, act in enumerate((report.get('topActionList') or [])[:25], 1):
        flags_str = ', '.join(act.get('qualityFlags') or [])
        lines.append(f"{idx}. **{act['url']}** (`{act['qualityTier']}` · `{act['routine']}`) — {flags_str}")

    return '\n'.join(lines)


def run_monitor(hours: float = 24.0, sync_local: bool = True) -> dict:
    now = dt.datetime.now(dt.timezone.utc)
    cutoff = now - dt.timedelta(hours=hours)
    since_iso = cutoff.replace(microsecond=0).isoformat().replace('+00:00', 'Z')

    repos = _discover_fleet_repos()
    sync_warnings: list[str] = []
    if sync_local:
        try:
            synced_local_count = _sync_local_scratch_repos(repos, warnings=sync_warnings)
        except Exception as exc:
            synced_local_count = 0
            sync_warnings.append(f'local_sync_pool_error: {exc}')
    else:
        synced_local_count = 0

    by_canonical_key: dict[tuple[str, str], dict] = {}

    # 1. Read local `~/.claude/logs/internal-proof-log.jsonl` (filtering out excluded client repos)
    local_log = Path.home() / '.claude/logs/internal-proof-log.jsonl'
    if local_log.is_file():
        for ln in local_log.read_text(errors='ignore').splitlines():
            if not ln.strip():
                continue
            try:
                rec = json.loads(ln)
                if (
                    str(rec.get('repo') or '').startswith('tmp')
                    or str(rec.get('jobId') or '').startswith('test-')
                    or rec.get('routine') == 'Synthetic test fixture'
                ):
                    continue
                rt, pub_st = _extract_valid_log_route_and_status(rec)
                if not rt:
                    continue
                full_repo = _canonical_repo_for_name(str(rec.get('repoFull') or rec.get('repo') or rec.get('site') or ''))
                if full_repo not in OWNED_FLEET_REPOS and full_repo != 'EXCLUDED' and rec.get('site'):
                    site_repo = _canonical_repo_for_name(str(rec.get('site') or ''))
                    if site_repo == 'EXCLUDED' or site_repo in OWNED_FLEET_REPOS:
                        full_repo = site_repo
                if not full_repo or full_repo == 'EXCLUDED' or full_repo in EXCLUDED_CLIENT_REPOS:
                    continue
                rec = _normalize_logged_exemption(rec, full_repo)
                ts_str = str(rec.get('timestamp') or rec.get('ts') or '')
                if not ts_str:
                    continue
                ts = dt.datetime.fromisoformat(ts_str.replace('Z', '+00:00'))
                if ts >= cutoff:
                    if pub_st in UNPUBLISHED_LOG_STATUSES or (pub_st and pub_st != 'published'):
                        norm_chk = '/' + rt.strip('/')
                        if not _fetch_route_text_for_quality(full_repo, norm_chk, ref='main').strip():
                            continue
                    scored = evaluate_page_quality(rec, full_repo)
                    norm_rt = '/' + str(scored.get('route') or '').strip('/')
                    leaf_rt = '/' + norm_rt.strip('/').split('/')[-1]
                    by_canonical_key[(full_repo, leaf_rt)] = scored
            except Exception:
                pass

    # 2. Scan all 35 owned fleet repos on GitHub + synced local checkouts in parallel
    def _safe_scan_repo(repo_item: tuple[str, str]) -> list[dict]:
        try:
            return _scan_repo_window(repo_item, since_iso)
        except Exception as exc:
            sync_warnings.append(f'{repo_item[0]}: scan window exception: {exc}')
            return []

    with ThreadPoolExecutor(max_workers=10) as pool:
        for repo_events in pool.map(_safe_scan_repo, repos):
            for ev in repo_events:
                full_repo = _canonical_repo_for_name(str(ev.get('repoFull') or ev.get('site') or ''))
                if full_repo in EXCLUDED_CLIENT_REPOS or full_repo == 'EXCLUDED':
                    continue
                raw_ev_rt = str(ev.get('route') or '').strip()
                if not raw_ev_rt or not raw_ev_rt.strip('/'):
                    continue
                norm_rt = '/' + raw_ev_rt.strip('/')
                leaf_rt = '/' + norm_rt.strip('/').split('/')[-1]
                ckey = (full_repo, leaf_rt)
                prev = by_canonical_key.get(ckey)
                if prev is None:
                    by_canonical_key[ckey] = ev
                else:
                    # Prefer the more specific route path (e.g. `/guides/foo` over `/foo`) and latest proof state
                    if len(norm_rt) > len('/' + str(prev.get('route') or '').strip('/')):
                        by_canonical_key[ckey] = ev
                    elif ev.get('usedInternalProof') and not prev.get('usedInternalProof'):
                        by_canonical_key[ckey] = ev

    all_events = list(by_canonical_key.values())

    strong_pages = [e for e in all_events if e.get('qualityTier') == 'strong']
    thin_pages = [e for e in all_events if e.get('qualityTier') == 'thin']
    empty_pages = [e for e in all_events if e.get('qualityTier') == 'empty']
    exempt_pages = [e for e in all_events if e.get('qualityTier') == 'exempt']

    # Backward-compatible lists
    with_proof = [e for e in all_events if e.get('usedInternalProof')]
    empty_exempt = [e for e in all_events if e.get('qualityTier') == 'exempt']
    empty_actionable = [e for e in all_events if e.get('qualityTier') == 'empty']

    by_routine: dict[str, dict] = {}
    routine_flags: dict[str, Counter] = {}
    by_site: dict[str, dict] = {}
    site_flags: dict[str, Counter] = {}

    for e in all_events:
        rt_raw = str(e.get('routine') or 'unknown')
        rt_fam = _normalize_routine_label(rt_raw)
        site_name = str(e.get('site') or 'unknown')
        tier = str(e.get('qualityTier') or 'empty')
        qflags = list(e.get('qualityFlags') or [])

        for key_label, store, flag_store in ((rt_fam, by_routine, routine_flags), (site_name, by_site, site_flags)):
            bucket = store.setdefault(
                key_label,
                {
                    'totalPublished': 0,
                    'withInternalProof': 0,
                    'emptyExempt': 0,
                    'emptyActionable': 0,
                    'strong': 0,
                    'thin': 0,
                    'empty': 0,
                    'exempt': 0,
                    'topQualityGap': None,
                },
            )
            bucket['totalPublished'] += 1
            if e.get('usedInternalProof'):
                bucket['withInternalProof'] += 1
            if tier in ('strong', 'thin', 'empty', 'exempt'):
                bucket[tier] += 1
            if tier == 'exempt':
                bucket['emptyExempt'] += 1
            elif tier == 'empty':
                bucket['emptyActionable'] += 1
            if tier in ('thin', 'empty'):
                c = flag_store.setdefault(key_label, Counter())
                for fl in qflags:
                    c[fl] += 1

    for rt_k, bucket in by_routine.items():
        c = routine_flags.get(rt_k)
        if c:
            top_fl, top_cnt = c.most_common(1)[0]
            bucket['topQualityGap'] = f'{top_fl} ({top_cnt} pages)'

    for st_k, bucket in by_site.items():
        c = site_flags.get(st_k)
        if c:
            top_fl, top_cnt = c.most_common(1)[0]
            bucket['topQualityGap'] = f'{top_fl} ({top_cnt} pages)'

    routine_hotspots = [
        {
            'routine': k,
            **v,
            'topReason': v['topQualityGap'] or 'none',
        }
        for k, v in sorted(by_routine.items(), key=lambda kv: (kv[1]['empty'] + kv[1]['thin'], kv[1]['empty']), reverse=True)
        if (v['empty'] + v['thin']) > 0
    ]

    site_hotspots = [
        {
            'site': k,
            **v,
            'topReason': v['topQualityGap'] or 'none',
        }
        for k, v in sorted(by_site.items(), key=lambda kv: (kv[1]['empty'] + kv[1]['thin'], kv[1]['empty']), reverse=True)
        if (v['empty'] + v['thin']) > 0
    ]

    # Top Action List: prioritize `empty` pages first (tagline-only / no proof), then `thin` pages with most flags / lowest score
    action_candidates = sorted(
        empty_pages + thin_pages,
        key=lambda e: (
            0 if e.get('qualityTier') == 'empty' else 1,
            (e.get('qualitySignals') or {}).get('qualityScorePct', 0),
            -len(e.get('qualityFlags') or []),
            str(e.get('site') or ''),
            str(e.get('route') or ''),
        ),
    )
    top_action_list = [
        {
            'url': e.get('url'),
            'site': e.get('site'),
            'route': e.get('route'),
            'routine': _normalize_routine_label(str(e.get('routine') or '')),
            'qualityTier': e.get('qualityTier'),
            'qualityScorePct': (e.get('qualitySignals') or {}).get('qualityScorePct', 0),
            'qualityFlags': e.get('qualityFlags') or [],
        }
        for e in action_candidates
    ]

    report = {
        'checkedAt': now.replace(microsecond=0).isoformat().replace('+00:00', 'Z'),
        'windowHours': hours,
        'since': since_iso,
        'fleetReposScanned': len(repos),
        'localCheckoutsSynced': synced_local_count,
        'localSyncWarnings': sync_warnings,
        'totalPagesPublished': len(all_events),
        'pagesWithInternalProof': len(with_proof),
        'pagesEmptyLegitimateExemption': len(empty_exempt),
        'pagesEmptyActionable': len(empty_actionable),
        'fleetScorecard': {
            'totalNewPages': len(all_events),
            'strongPages': len(strong_pages),
            'thinPages': len(thin_pages),
            'emptyPages': len(empty_pages),
            'exemptPages': len(exempt_pages),
        },
        'routineBreakdown': by_routine,
        'siteBreakdown': by_site,
        'routineHotspots': routine_hotspots,
        'siteHotspots': site_hotspots,
        'topActionList': top_action_list,
        'strongPages': strong_pages,
        'thinPages': thin_pages,
        'emptyPages': empty_pages,
        'exemptPages': exempt_pages,
        'actionableEmptyPages': empty_actionable,
        'exemptEmptyPages': empty_exempt,
        'withProofPages': with_proof,
    }
    report['ceoSummaryMarkdown'] = format_ceo_summary(report)
    return report


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--hours', type=float, default=24.0, help='Lookback window in hours (default: 24.0)')
    p.add_argument('--summary', action='store_true', help='Print concise CEO daily summary markdown instead of raw JSON')
    args = p.parse_args()
    report = run_monitor(hours=args.hours)
    if args.summary:
        print(report['ceoSummaryMarkdown'])
    else:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())

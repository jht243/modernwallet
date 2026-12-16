import { BENEFIT_SPOKES } from "./benefits-spokes";
import type { SpokeEntry } from "./types";
import { FLEET_TOOL_SPOKES } from "./spokes-fleet-tools";
import { AUTO_SPOKES } from "./spokes-auto";
import { MORTGAGE_SPOKES } from "./spokes-mortgage";
import { REAL_ESTATE_SPOKES } from "./spokes-real-estate";
import { RETIREMENT_SPOKES } from "./spokes-retirement";
import { INVESTING_SPOKES } from "./spokes-investing";
import { PORTFOLIO_SPOKES } from "./spokes-portfolio";
import { NET_WORTH_SPOKES } from "./spokes-net-worth";
import { BUDGET_SPOKES } from "./spokes-budget";
import { TAX_RESOLUTION_SPOKES } from "./spokes-tax-resolution";
import { ESTATE_PLANNING_SPOKES } from "./spokes-estate-planning";
import { PROBATE_SPOKES } from "./spokes-probate";
import { ELDER_CARE_SPOKES } from "./spokes-elder-care";
import { BUSINESS_FINANCING_SPOKES } from "./spokes-business-financing";
import { PERSONAL_LOAN_SPOKES } from "./spokes-personal-loan";
import { SELF_EMPLOYED_SPOKES } from "./spokes-self-employed";
import { GIG_DRIVER_SPOKES } from "./spokes-gig-drivers";
import { GIG_ONLINE_SPOKES } from "./spokes-gig-online";
import { MILEAGE_SPOKES } from "./spokes-mileage";
import { FREELANCE_RATE_SPOKES } from "./spokes-freelance-rate";
import { S_CORP_SPOKES, QUARTERLY_SPOKE } from "./spokes-s-corp";
import { CHECKLIST_SPOKES } from "./spokes-checklists";
import { AUTOCOMPLETE_1209_SPOKES } from "./spokes-autocomplete-1209";
import { AUTOCOMPLETE_1216_SPOKES } from "./spokes-autocomplete-1216";
import { TOOL_USAGE_1216_SPOKES } from "./spokes-tool-usage-1216";

// Aggregator for all spoke pages across calculators. Phase 2 adds one spokes-*.ts file per
// calculator and spreads it here. Pillar 1 = tax-resolution; Pillar 2 = estate-planning;
// Pillar 3 = probate; Pillar 4 = elder-care.
export const SPOKES: SpokeEntry[] = [
  ...FLEET_TOOL_SPOKES,
  ...AUTO_SPOKES,
  ...MORTGAGE_SPOKES,
  ...REAL_ESTATE_SPOKES,
  ...RETIREMENT_SPOKES,
  ...INVESTING_SPOKES,
  ...PORTFOLIO_SPOKES,
  ...NET_WORTH_SPOKES,
  ...BUDGET_SPOKES,
  ...BENEFIT_SPOKES,
  ...TAX_RESOLUTION_SPOKES,
  ...ESTATE_PLANNING_SPOKES,
  ...PROBATE_SPOKES,
  ...ELDER_CARE_SPOKES,
  ...BUSINESS_FINANCING_SPOKES,
  ...PERSONAL_LOAN_SPOKES,
  // Self-employed / 1099 silo (2026-09-05).
  ...SELF_EMPLOYED_SPOKES,
  ...GIG_DRIVER_SPOKES,
  ...GIG_ONLINE_SPOKES,
  ...MILEAGE_SPOKES,
  ...FREELANCE_RATE_SPOKES,
  // Business-structure pillar + the quarterly spoke that belongs under self-employment tax.
  ...S_CORP_SPOKES,
  ...QUARTERLY_SPOKE,
  // Home buying / selling / renting / landlord checklists (mindmap-pass 2026-10-25).
  ...CHECKLIST_SPOKES,
  // Autocomplete pass (2026-12-09).
  ...AUTOCOMPLETE_1209_SPOKES,
  ...AUTOCOMPLETE_1216_SPOKES,
  // Tool-usage pass (2026-12-16): PMI, 1031 exchange and lease vs buy calculators.
  ...TOOL_USAGE_1216_SPOKES,
];

export const SPOKE_BY_PATH: Record<string, SpokeEntry> = Object.fromEntries(
  SPOKES.map((s) => [`${s.calculator}/${s.slug}`, s]),
);

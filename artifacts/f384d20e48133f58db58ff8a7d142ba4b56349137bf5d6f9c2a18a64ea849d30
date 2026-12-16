// APY engine — standalone. Regulation DD (12 CFR part 1030, Appendix A) defines the annual percentage yield as
//   APY = 100 [ (1 + Interest / Principal) ^ (365 / Days in term) - 1 ]
// on a 365-day year, assuming principal and interest stay on deposit. For a stated annual rate r compounded n
// times a year, the equivalent form is APY = (1 + r / n)^n - 1; daily compounding uses n = 365.
//
// Earnings with deposits: the engine converts the APY to an effective monthly rate, (1 + APY)^(1/12) - 1, and
// adds each monthly deposit at the end of its month. Tiered, promotional or variable rates are NOT modeled.

export const COMPOUNDING = [
  { id: "daily", label: "Daily (365)", n: 365 },
  { id: "monthly", label: "Monthly (12)", n: 12 },
  { id: "quarterly", label: "Quarterly (4)", n: 4 },
  { id: "semiannual", label: "Semiannually (2)", n: 2 },
  { id: "annual", label: "Annually (1)", n: 1 },
] as const;

export type CompoundingId = (typeof COMPOUNDING)[number]["id"];

export function periodsPer(id: CompoundingId): number {
  return COMPOUNDING.find((c) => c.id === id)?.n ?? 365;
}

/** Rate and APY in percent. */
export function rateToApy(ratePct: number, n: number): number {
  if (!(n > 0) || ratePct < 0) return 0;
  return (Math.pow(1 + ratePct / 100 / n, n) - 1) * 100;
}

export function apyToRate(apyPct: number, n: number): number {
  if (!(n > 0) || apyPct < 0) return 0;
  return n * (Math.pow(1 + apyPct / 100, 1 / n) - 1) * 100;
}

export interface EarningsInput {
  balance: number;
  monthlyDeposit: number;
  years: number;
  apyPct: number;
}

export interface EarningsYear {
  year: number;
  deposits: number;
  interest: number;
  endBalance: number;
}

export interface EarningsResult {
  endBalance: number;
  totalDeposits: number;
  totalInterest: number;
  firstYearInterestOnBalance: number;
  schedule: EarningsYear[];
}

export function computeEarnings(input: EarningsInput): EarningsResult {
  const { balance, monthlyDeposit, years, apyPct } = input;
  const months = Math.round(years * 12);
  const empty: EarningsResult = { endBalance: balance, totalDeposits: 0, totalInterest: 0, firstYearInterestOnBalance: 0, schedule: [] };
  if (!(months > 0) || apyPct < 0) return empty;
  const rm = Math.pow(1 + apyPct / 100, 1 / 12) - 1;
  let bal = balance;
  let totalInterest = 0;
  let totalDeposits = 0;
  let yInt = 0;
  let yDep = 0;
  const schedule: EarningsYear[] = [];
  for (let m = 1; m <= months; m++) {
    const i = bal * rm;
    bal += i + monthlyDeposit;
    totalInterest += i;
    totalDeposits += monthlyDeposit;
    yInt += i;
    yDep += monthlyDeposit;
    if (m % 12 === 0 || m === months) {
      schedule.push({ year: Math.ceil(m / 12), deposits: yDep, interest: yInt, endBalance: bal });
      yInt = 0;
      yDep = 0;
    }
  }
  return {
    endBalance: bal,
    totalDeposits,
    totalInterest,
    firstYearInterestOnBalance: balance * (Math.pow(1 + apyPct / 100, 1) - 1),
    schedule,
  };
}

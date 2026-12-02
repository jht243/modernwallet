// Monte Carlo retirement simulation. Fully deterministic: a fixed seed (mulberry32) drives every path,
// so the same inputs always give the same answer.
// Method: each year the balance first pays that year's withdrawal (grown by inflation), then earns a
// random annual return drawn from a log-normal distribution whose arithmetic mean and standard
// deviation equal the reader's inputs. A path "succeeds" when the balance stays above zero through
// the final year. Taxes, fees, changing spending and fat-tailed real-world returns are NOT modeled.
// This is a planning model, not a forecast.

export interface McInput {
  balance: number;
  /** First-year withdrawal in today's dollars. */
  withdrawal: number;
  /** Expected (arithmetic mean) annual return, percent. */
  meanPct: number;
  /** Annual standard deviation of returns, percent. */
  volPct: number;
  inflationPct: number;
  years: number;
}

export const MC_TRIALS = 2000;
export const MC_SEED = 20261202;

function mulberry32(a: number) {
  return function () {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export interface McResult {
  trials: number;
  successRate: number;
  /** Nominal ending balances. */
  p10: number;
  p50: number;
  p90: number;
  straightLineEnd: number;
  straightLineLasts: boolean;
  /** Years the straight-line plan lasts (years if it never runs out). */
  straightLineYears: number;
  /** Percentile balance by year (index 0 = start), nominal dollars. */
  fan: { p10: number[]; p50: number[]; p90: number[]; line: number[] };
  /** Median year the money ran out among failing paths, or null. */
  medianDepletionYear: number | null;
}

function pct(sorted: number[], p: number): number {
  if (!sorted.length) return 0;
  const idx = Math.min(sorted.length - 1, Math.max(0, Math.floor(p * (sorted.length - 1))));
  return sorted[idx];
}

export function computeMonteCarlo(i: McInput, trials = MC_TRIALS, seed = MC_SEED): McResult {
  const years = Math.max(1, Math.round(i.years));
  const m = i.meanPct / 100;
  const s = Math.max(0, i.volPct) / 100;
  const infl = i.inflationPct / 100;
  // Log-normal parameters matching the arithmetic mean m and standard deviation s.
  const sigma2 = Math.log(1 + (s * s) / ((1 + m) * (1 + m)));
  const mu = Math.log(1 + m) - sigma2 / 2;
  const sigma = Math.sqrt(sigma2);

  const rnd = mulberry32(seed);
  const normal = () => {
    const u1 = Math.max(rnd(), 1e-12);
    const u2 = rnd();
    return Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
  };

  const ends: number[] = [];
  const byYear: number[][] = Array.from({ length: years + 1 }, () => []);
  let ok = 0;
  const depletion: number[] = [];
  for (let t = 0; t < trials; t++) {
    let b = i.balance;
    byYear[0].push(b);
    let failedAt = 0;
    for (let y = 1; y <= years; y++) {
      if (b > 0) {
        b -= i.withdrawal * Math.pow(1 + infl, y - 1);
        if (b <= 0) {
          b = 0;
          if (!failedAt) failedAt = y;
        } else {
          b *= Math.exp(mu + sigma * normal());
        }
      } else {
        normal();
      }
      byYear[y].push(b);
    }
    if (!failedAt && b > 0) ok++;
    else depletion.push(failedAt || years);
    ends.push(b);
  }
  byYear.forEach((a) => a.sort((x, y) => x - y));
  ends.sort((x, y) => x - y);
  depletion.sort((x, y) => x - y);

  // Straight line: every year earns exactly the mean return (volatility 0).
  let line = i.balance;
  const lineSeries = [line];
  let lineYears = years;
  let lineDepleted = false;
  for (let y = 1; y <= years; y++) {
    if (line > 0) {
      line -= i.withdrawal * Math.pow(1 + infl, y - 1);
      if (line <= 0) {
        line = 0;
        if (!lineDepleted) lineYears = y;
        lineDepleted = true;
      } else line *= 1 + m;
    }
    lineSeries.push(line);
  }

  return {
    trials,
    successRate: ok / trials,
    p10: pct(ends, 0.1),
    p50: pct(ends, 0.5),
    p90: pct(ends, 0.9),
    straightLineEnd: line,
    straightLineLasts: !lineDepleted,
    straightLineYears: lineYears,
    fan: {
      p10: byYear.map((a) => pct(a, 0.1)),
      p50: byYear.map((a) => pct(a, 0.5)),
      p90: byYear.map((a) => pct(a, 0.9)),
      line: lineSeries,
    },
    medianDepletionYear: depletion.length ? pct(depletion, 0.5) : null,
  };
}

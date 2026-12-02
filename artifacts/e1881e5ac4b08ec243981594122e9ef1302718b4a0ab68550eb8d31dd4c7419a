import { useMemo, useState } from "react";
import { computeMonteCarlo, MC_SEED, MC_TRIALS, type McInput } from "../lib/monte-carlo-retirement";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// Monte Carlo retirement island. Seeded and deterministic: the same inputs always return the same
// result. Shows the share of simulated paths where the money lasts, 10th/50th/90th percentile ending
// balances and a straight-line comparison, plus a fan chart of percentile paths. The chart redraws
// without animation, so reduced-motion readers see the same final chart.

interface Props {
  initialData?: Partial<McInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: McInput = { balance: 1000000, withdrawal: 40000, meanPct: 6, volPct: 12, inflationPct: 3, years: 30 };

export default function MonteCarloRetirementCalculator({ initialData, heading, subheading }: Props) {
  const [input, setInput] = useState<McInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computeMonteCarlo(input), [input]);
  const set = (p: Partial<McInput>) => setInput((s) => ({ ...s, ...p }));
  const ok = input.balance > 0 && input.years > 0;
  const W = 320;
  const H = 150;
  const maxV = Math.max(...r.fan.p90, ...r.fan.line, 1);
  const n = r.fan.p50.length - 1;
  const path = (a: number[]) => a.map((v, i) => `${i === 0 ? "M" : "L"}${((i / Math.max(n, 1)) * W).toFixed(1)},${(H - (v / maxV) * H).toFixed(1)}`).join(" ");

  return (
    <div style={S.wrap}>
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid}>
        <div style={S.inputs}>
          <Field label="Starting balance"><MoneyInput value={input.balance} onChange={(v) => set({ balance: v })} /></Field>
          <Field label="First-year withdrawal (today's dollars)"><MoneyInput value={input.withdrawal} onChange={(v) => set({ withdrawal: v })} /></Field>
          <div style={S.twoCol}>
            <Field label="Expected return"><PctInput value={input.meanPct} onChange={(v) => set({ meanPct: v })} label="Expected annual return" /></Field>
            <Field label="Volatility (std. dev.)"><PctInput value={input.volPct} onChange={(v) => set({ volPct: v })} label="Volatility, standard deviation" /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Inflation"><PctInput value={input.inflationPct} onChange={(v) => set({ inflationPct: v })} label="Inflation" /></Field>
            <Field label="Years in retirement"><NumInput value={input.years} onChange={(v) => set({ years: Math.min(60, Math.max(1, Math.floor(v))) })} /></Field>
          </div>
          <p style={S.hint}>
            Withdrawals rise with inflation each year. Volatility is the yearly standard deviation of returns, so 0% reproduces the straight-line
            projection. The starting numbers are placeholders, not recommendations.
          </p>
        </div>

        <div style={S.results}>
          {!ok && <div style={S.disclaimer}>Enter a starting balance and at least one year.</div>}
          {ok && (
            <>
              <div style={S.bigStat} aria-live="polite">
                <span style={S.bigLabel}>Simulated chance the money lasts</span>
                <span style={S.bigValue}>{(r.successRate * 100).toFixed(1)}%</span>
                <span style={S.bigSub}>
                  {Math.round(r.successRate * r.trials).toLocaleString("en-US")} of {r.trials.toLocaleString("en-US")} simulated paths last {Math.round(input.years)} years.
                  {r.medianDepletionYear ? ` In the paths that fail, the median path runs out in year ${r.medianDepletionYear}.` : ""}
                </span>
              </div>
              <div style={S.statRow}>
                <Stat label="10th percentile ending balance" value={fmtUSD(r.p10)} />
                <Stat label="Median ending balance" value={fmtUSD(r.p50)} />
                <Stat label="90th percentile ending balance" value={fmtUSD(r.p90)} />
                <Stat label="Straight-line result" value={r.straightLineLasts ? `${fmtUSD(r.straightLineEnd)} left` : `Runs out in year ${r.straightLineYears}`} />
              </div>
              <svg
                viewBox={`0 0 ${W} ${H + 4}`}
                role="img"
                aria-label={`Balance by year. Median path ends at ${fmtUSD(r.p50)}, 10th percentile at ${fmtUSD(r.p10)}, 90th percentile at ${fmtUSD(r.p90)}; straight-line ends at ${fmtUSD(r.straightLineEnd)}.`}
                style={{ width: "100%", height: "auto", background: "#fff", border: "1px solid #E0EBE7", borderRadius: 8 }}
              >
                <path d={path(r.fan.p90)} fill="none" stroke="#0E7C66" strokeWidth="1.5" strokeDasharray="4 3" />
                <path d={path(r.fan.p50)} fill="none" stroke="#0E7C66" strokeWidth="2.5" />
                <path d={path(r.fan.p10)} fill="none" stroke="#C2410C" strokeWidth="1.5" strokeDasharray="4 3" />
                <path d={path(r.fan.line)} fill="none" stroke="#1D4ED8" strokeWidth="1.5" />
              </svg>
              <div style={{ fontSize: "0.74rem", color: "#555" }}>
                Green solid: median path. Green dashed: 90th percentile. Orange dashed: 10th percentile. Blue: straight-line at the expected return.
              </div>
            </>
          )}
          <div style={S.disclaimer}>
            Modeled estimate, not a forecast. {MC_TRIALS.toLocaleString("en-US")} paths with fixed seed {MC_SEED}, annual log-normal returns from your mean and
            volatility, inflation-adjusted withdrawals, success meaning the balance stays above zero through the last year. It ignores taxes, fees,
            changing spending and the fat tails of real markets. Balances are in future (nominal) dollars.
          </div>
        </div>
      </div>
    </div>
  );
}

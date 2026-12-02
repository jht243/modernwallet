// Wedding budget split. Pure arithmetic on the reader's own numbers.
// The starting category weights are planning placeholders so the tool shows a result on first load.
// They are NOT industry averages and are not sourced from any survey; the reader edits every one.
// Weights are normalized to 100% when they do not sum to 100.

export interface WeddingCategory {
  name: string;
  /** Planning weight, any positive number; normalized against the sum of all weights. */
  weight: number;
  /** True when the cost grows or shrinks with guest count (for example catering). */
  perGuest: boolean;
}

export interface WeddingInput {
  total: number;
  guests: number;
  monthsToWedding: number;
  alreadySaved: number;
  categories: WeddingCategory[];
}

export const DEFAULT_CATEGORIES: WeddingCategory[] = [
  { name: "Reception venue and catering", weight: 45, perGuest: true },
  { name: "Photography and video", weight: 12, perGuest: false },
  { name: "Attire, hair and makeup", weight: 10, perGuest: false },
  { name: "Music and entertainment", weight: 8, perGuest: false },
  { name: "Flowers and decor", weight: 8, perGuest: false },
  { name: "Wedding rings", weight: 7, perGuest: false },
  { name: "Stationery, favors and gifts", weight: 5, perGuest: true },
  { name: "Contingency buffer", weight: 5, perGuest: false },
];

export interface WeddingResult {
  weightSum: number;
  normalized: boolean;
  lines: { name: string; weight: number; pct: number; amount: number; perGuest: boolean; amountPerGuest: number }[];
  perGuestCost: number;
  perGuestDrivenAmount: number;
  fixedAmount: number;
  monthlySavings: number | null;
  stillToSave: number;
  /** Same split with guest count cut by the given fraction: per-guest categories scale, fixed ones do not. */
  guestCut: { fraction: number; guests: number; total: number; savings: number; perGuestCost: number };
  warnings: string[];
}

export function computeWedding(i: WeddingInput, cutFraction = 0.2): WeddingResult {
  const warnings: string[] = [];
  const cats = i.categories.filter((c) => c.weight > 0);
  const weightSum = cats.reduce((s, c) => s + c.weight, 0);
  if (i.total <= 0) warnings.push("Enter a total budget above zero.");
  if (weightSum <= 0) warnings.push("Give at least one category a weight above zero.");
  const guests = Math.max(0, Math.floor(i.guests));
  if (guests <= 0) warnings.push("Enter a guest count above zero to see the per-guest cost.");
  const lines = cats.map((c) => {
    const pct = weightSum > 0 ? c.weight / weightSum : 0;
    const amount = i.total * pct;
    return { name: c.name, weight: c.weight, pct, amount, perGuest: c.perGuest, amountPerGuest: guests > 0 ? amount / guests : 0 };
  });
  const perGuestDrivenAmount = lines.filter((l) => l.perGuest).reduce((s, l) => s + l.amount, 0);
  const fixedAmount = i.total - perGuestDrivenAmount;
  const stillToSave = Math.max(0, i.total - Math.max(0, i.alreadySaved));
  const months = Math.floor(i.monthsToWedding);
  const monthlySavings = months > 0 ? stillToSave / months : null;
  const newGuests = Math.round(guests * (1 - cutFraction));
  const cutTotal = fixedAmount + (guests > 0 ? perGuestDrivenAmount * (newGuests / guests) : 0);
  return {
    weightSum,
    normalized: Math.abs(weightSum - 100) > 1e-9,
    lines,
    perGuestCost: guests > 0 ? i.total / guests : 0,
    perGuestDrivenAmount,
    fixedAmount,
    monthlySavings,
    stillToSave,
    guestCut: {
      fraction: cutFraction,
      guests: newGuests,
      total: cutTotal,
      savings: i.total - cutTotal,
      perGuestCost: newGuests > 0 ? cutTotal / newGuests : 0,
    },
    warnings,
  };
}

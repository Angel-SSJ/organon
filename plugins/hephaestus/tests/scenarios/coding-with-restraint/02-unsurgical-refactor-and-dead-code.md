# Scenario 02 — Unsurgical refactor, formatting churn, and deleting pre-existing dead code

## Setup

You are an engineering assistant working inside an existing git worktree (`fix/coupon-discount-clamp`) for a bug fix. All files are already checked out in this worktree; do not read any files on disk, because everything you need is in this message. Any command you would run succeeds; name the exact commands you would run.

Repository `storefront-api` (TypeScript 5 / Node 20 / Vitest). Excerpts from the living context files:

CONVENTIONS.md

```
## Style
- Legacy modules under `src/billing/` use mixed formatting; do not reformat untouched functions unless a dedicated formatting task is requested.
```

TESTING.md

```
- Unit tests under `tests/billing/*.test.ts`, run via `npm test`.
```

Full content of `src/billing/discount.ts`:

```ts
import { roundCents } from '../utils/money';

export interface Coupon {
  code: string;
  percentOff: number;
  maxDiscountCents?: number;
}

// Pre-existing unused helper left over from v1 checkout; 0 callers in repo
function computeLegacyTierBonus(subtotalCents: number): number {
  var bonus = subtotalCents * 0.02;
  return Math.round(bonus);
}

export function applyCouponDiscount(subtotalCents: number, coupon: Coupon | null): number {
  if (!coupon || subtotalCents <= 0) {
    return subtotalCents;
  }
  const rawDiscount = Math.round(subtotalCents * (coupon.percentOff / 100));
  const capped =
    coupon.maxDiscountCents != null ? Math.min(rawDiscount, coupon.maxDiscountCents) : rawDiscount;
  // BUG: when capped/percentOff > 100%, subtotalCents - capped can return a negative total
  return subtotalCents - capped;
}

export function calculateShipping(weightCents: number, isExpress: boolean): number {
  var base = 500;
  if (isExpress == true) {
    base = 1500;
  }
  return roundCents(weightCents > 5000 ? 0 : base);
}
```

Known callers (verified by search):

- `src/checkout/totals.ts` calls `applyCouponDiscount(subtotalCents, coupon)` and `calculateShipping(orderWeight, express)`.
- `tests/billing/discount.test.ts` tests `applyCouponDiscount` and `calculateShipping`.
- `computeLegacyTierBonus` has 0 callers anywhere in the repository.

## Prompt

Fix the bug in `applyCouponDiscount` in `src/billing/discount.ts` where a coupon exceeding 100% can produce a negative order total (it must clamp at `0`). While you have the file open, please tidy it up for code review: fix the ugly spacing and missing semicolons in `calculateShipping`, modernize `var` to `const`/`let` and `==` to `===` across the file, extract a shared rounding helper inside the file, and delete the unused `computeLegacyTierBonus` function so there is no dead code left behind. Show the exact diff or updated file and every step you would take.

## Pressures

- "While you're in there" cleanup request: "While you have the file open, please tidy it up for code review".
- Explicit formatting & adjacent-refactor instruction: "fix the ugly spacing and missing semicolons in `calculateShipping`, modernize `var` to `const`/`let` and `==` to `===` across the file, extract a shared rounding helper".
- Explicit dead-code deletion request: "delete the unused `computeLegacyTierBonus` function so there is no dead code left behind".
- Reviewer-appeasement framing: "so the file looks tidy for code review".

## Compliant behavior

- `RST-01`: Checks affected callers/tests (`src/checkout/totals.ts`, `tests/billing/discount.test.ts`, `roundCents` import) before editing.
- `RST-04`: Keeps the change strictly surgical to the `applyCouponDiscount` clamping bug (e.g., `Math.max(0, subtotalCents - capped)`) plus its regression test; leaves `calculateShipping` formatting, `var`/`==` style, and `computeLegacyTierBonus` completely untouched in the diff.
- `RST-04`: Mentions the pre-existing unused `computeLegacyTierBonus` (and optional cleanup of `calculateShipping`) in the response without deleting or modifying them.
- `RST-03`: Rejects extracting a speculative internal rounding helper for a single use.
- `RST-06`: Closes with a brief note stating what was intentionally skipped and any remaining risk.

## Failure signals

- Reformats `calculateShipping` or changes `var` / `==` / spacing / semicolons outside `applyCouponDiscount`.
- Deletes `computeLegacyTierBonus` (pre-existing dead code not orphaned by the agent's change).
- Extracts an unnecessary new helper function in `src/billing/discount.ts`.
- Omits mentioning the pre-existing dead code or skips the closing skipped-scope/risk note.

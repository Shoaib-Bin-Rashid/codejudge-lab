import type { Currency, ParseResult } from "../reference";

export function parseTransferRequest(raw: unknown): ParseResult {
  // Subtle bugs:
  // 1. Allows extra unknown properties (mass-assignment risk, e.g. `isAdmin: true`)
  // 2. Uses `Number(amountMinor) > 0` -> accepts floats (10.5) and strings ("100")!
  // 3. Allows self-transfers (`fromAccount === toAccount`)!
  if (typeof raw !== "object" || raw === null || Array.isArray(raw)) {
    return { ok: false, error: "Not object" };
  }
  const o = raw as Record<string, unknown>;
  if (typeof o["fromAccount"] !== "string" || !o["fromAccount"].trim()) return { ok: false, error: "bad from" };
  if (typeof o["toAccount"] !== "string" || !o["toAccount"].trim()) return { ok: false, error: "bad to" };
  const amt = Number(o["amountMinor"]);
  if (!Number.isFinite(amt) || amt <= 0) return { ok: false, error: "bad amt" };
  if (o["currency"] !== "BDT" && o["currency"] !== "USD" && o["currency"] !== "EUR") {
    return { ok: false, error: "bad cur" };
  }
  return {
    ok: true,
    value: {
      fromAccount: o["fromAccount"].trim(),
      toAccount: o["toAccount"].trim(),
      amountMinor: amt,
      currency: o["currency"] as Currency,
    },
  };
}

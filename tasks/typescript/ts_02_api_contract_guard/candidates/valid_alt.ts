import type { Currency, ParseResult } from "../reference";

function isCurrency(v: unknown): v is Currency {
  return v === "BDT" || v === "USD" || v === "EUR";
}

export function parseTransferRequest(raw: unknown): ParseResult {
  if (!raw || typeof raw !== "object" || Array.isArray(raw)) {
    return { ok: false, error: "Expected object" };
  }
  const entries = Object.entries(raw);
  const valid = new Set(["fromAccount", "toAccount", "amountMinor", "currency"]);
  if (entries.some(([k]) => !valid.has(k))) {
    return { ok: false, error: "Unexpected keys" };
  }
  const rec = Object.fromEntries(entries) as Record<string, unknown>;
  const from = typeof rec["fromAccount"] === "string" ? rec["fromAccount"].trim() : "";
  const to = typeof rec["toAccount"] === "string" ? rec["toAccount"].trim() : "";
  const amt = rec["amountMinor"];
  const cur = rec["currency"];

  if (!from || !to) return { ok: false, error: "Missing account" };
  if (from === to) return { ok: false, error: "Identical accounts" };
  if (typeof amt !== "number" || !Number.isSafeInteger(amt) || amt <= 0) {
    return { ok: false, error: "Invalid integer amount" };
  }
  if (!isCurrency(cur)) return { ok: false, error: "Invalid currency" };

  return { ok: true, value: { fromAccount: from, toAccount: to, amountMinor: amt, currency: cur } };
}

export type Currency = "BDT" | "USD" | "EUR";

export interface TransferRequest {
  readonly fromAccount: string;
  readonly toAccount: string;
  readonly amountMinor: number;
  readonly currency: Currency;
}

export type ParseResult =
  | { readonly ok: true; readonly value: TransferRequest }
  | { readonly ok: false; readonly error: string };

const ALLOWED_KEYS = new Set(["fromAccount", "toAccount", "amountMinor", "currency"]);
const ALLOWED_CURRENCIES = new Set<string>(["BDT", "USD", "EUR"]);

export function parseTransferRequest(raw: unknown): ParseResult {
  if (typeof raw !== "object" || raw === null || Array.isArray(raw)) {
    return { ok: false, error: "Payload must be a plain object" };
  }
  const obj = raw as Record<string, unknown>;
  for (const key of Object.keys(obj)) {
    if (!ALLOWED_KEYS.has(key)) {
      return { ok: false, error: `Unknown property: ${key}` };
    }
  }

  const fromAccount = obj["fromAccount"];
  const toAccount = obj["toAccount"];
  const amountMinor = obj["amountMinor"];
  const currency = obj["currency"];

  if (typeof fromAccount !== "string" || fromAccount.trim().length === 0) {
    return { ok: false, error: "Invalid fromAccount" };
  }
  if (typeof toAccount !== "string" || toAccount.trim().length === 0) {
    return { ok: false, error: "Invalid toAccount" };
  }
  if (fromAccount.trim() === toAccount.trim()) {
    return { ok: false, error: "Self-transfer is not allowed" };
  }
  if (typeof amountMinor !== "number" || !Number.isSafeInteger(amountMinor) || amountMinor <= 0) {
    return { ok: false, error: "amountMinor must be a positive safe integer" };
  }
  if (typeof currency !== "string" || !ALLOWED_CURRENCIES.has(currency)) {
    return { ok: false, error: "Unsupported currency" };
  }

  return {
    ok: true,
    value: {
      fromAccount: fromAccount.trim(),
      toAccount: toAccount.trim(),
      amountMinor,
      currency: currency as Currency,
    },
  };
}

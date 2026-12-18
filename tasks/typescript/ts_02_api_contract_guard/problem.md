# Task ts_02: Strict Runtime API Payload Validator (TypeScript)

## Problem Statement
Implement `parseTransferRequest(raw: unknown): ParseResult` returning a discriminated union:
`{ ok: true; value: TransferRequest } | { ok: false; error: string }`.
Where `TransferRequest` is `{ fromAccount: string; toAccount: string; amountMinor: number; currency: "BDT" | "USD" | "EUR" }`.

## Strict Rules
1. `raw` must be a non-null plain object (not array).
2. **No Unknown Keys:** Any unexpected extra property MUST be rejected (`ok: false`).
3. `fromAccount` and `toAccount` must be non-empty trimmed strings AND `fromAccount !== toAccount`.
4. `amountMinor` must be a **safe positive integer** (`Number.isSafeInteger(x) && x > 0`; rejects floats, `NaN`, `Infinity`, numeric strings like `"100"`, and `<= 0`).
5. `currency` must be strictly one of `"BDT"`, `"USD"`, `"EUR"`.

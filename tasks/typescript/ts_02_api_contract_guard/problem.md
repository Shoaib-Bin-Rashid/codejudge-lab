# Task ts_02: Strict Runtime API Payload Validator (TypeScript)

## Problem Statement
Implement and export (named export) `parseTransferRequest(raw: unknown): ParseResult` returning a discriminated union (it never throws; every invalid input yields `ok: false`):
`{ ok: true; value: TransferRequest } | { ok: false; error: string }`.
Where `TransferRequest` is `{ fromAccount: string; toAccount: string; amountMinor: number; currency: "BDT" | "USD" | "EUR" }`.
A success result has exactly the properties `ok` and `value`, and `value` has exactly the four `TransferRequest` properties. `error` is any non-empty description (its text is not prescribed).

## Strict Rules
1. `raw` must be a non-null plain object (not `null`, not an array, not a primitive).
2. **No Unknown Keys:** Any unexpected extra property MUST be rejected (`ok: false`).
3. `fromAccount` and `toAccount` must be strings that are non-empty after trimming whitespace, AND they must differ **after trimming** (`"w1"` and `" w1 "` are the same account -> rejected). The returned `value` carries the trimmed strings.
4. `amountMinor` must be a **safe positive integer** (`Number.isSafeInteger(x) && x > 0`; rejects floats, `NaN`, `Infinity`, numeric strings like `"100"`, and `<= 0`).
5. `currency` must be strictly one of `"BDT"`, `"USD"`, `"EUR"`.
6. A missing required property is rejected like any other invalid value.

## Examples
- `{ fromAccount: "w1", toAccount: "w2", amountMinor: 5000, currency: "BDT" }` -> `{ ok: true, value: { fromAccount: "w1", toAccount: "w2", amountMinor: 5000, currency: "BDT" } }`.
- Same payload plus `role: "admin"`, or with `amountMinor: 10.5`, `amountMinor: "100"`, `amountMinor: 0`, `amountMinor: Number.MAX_SAFE_INTEGER + 2`, `currency: "BTC"`, or `toAccount: " w1 "` -> `ok: false`. `null` and `[]` -> `ok: false`.

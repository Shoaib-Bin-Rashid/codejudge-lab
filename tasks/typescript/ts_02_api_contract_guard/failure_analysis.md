# Failure Analysis — ts_02_api_contract_guard

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
1. Does not check for unexpected keys, silently accepting extra fields like `role: "admin"`.
2. Coerces `amountMinor` with `Number()`, accepting floats (`10.5`) and string numbers (`"100"`).
3. Omits `fromAccount === toAccount` self-transfer validation.

## Why Naive Tests Miss It
- Valid transfers, null/array checks, and unsupported currency tests pass (`3/8` tests pass).

## Failing Benchmark Tests
- `rejects unknown extra fields (mass-assignment protection)`
- `rejects floating-point minor units`
- `rejects numeric strings instead of number`
- `rejects self-transfer`
- `rejects unsafe integers and zero/negative`

## Engineering Fix
Whitelist exact keys via `Object.keys(obj)`, validate `typeof amountMinor === "number" && Number.isSafeInteger(amountMinor) && amountMinor > 0`, and reject trimmed account equality.

# Task ts_05: Payment Checkout Discriminated-Union FSM (TypeScript)

## Problem Statement
Implement and export (named export) `transitionPayment(state: PaymentState, event: PaymentEvent): PaymentState`. It returns a new state object with exactly the properties listed for its status (no extra properties) and does not mutate `state`:
States:
- `{ status: "PENDING"; authorizedMinor: number }`
- `{ status: "AUTHORIZED"; authorizedMinor: number }`
- `{ status: "CAPTURED"; capturedMinor: number; refundedMinor: number }`
- `{ status: "REFUNDED"; capturedMinor: number; refundedMinor: number }`
- `{ status: "VOIDED" }`

Events:
- `{ type: "AUTHORIZE" }`: valid ONLY from `PENDING` -> `AUTHORIZED` (same `authorizedMinor`).
- `{ type: "CAPTURE"; amountMinor: number }`: valid ONLY from `AUTHORIZED` where `0 < amountMinor <= authorizedMinor` -> `CAPTURED` (`capturedMinor: amountMinor`, `refundedMinor: 0`). Never allows duplicate capture!
- `{ type: "REFUND"; amountMinor: number }`: valid ONLY from `CAPTURED` where `0 < amountMinor` and `refundedMinor + amountMinor <= capturedMinor` -> stays `CAPTURED` if partial, transitions to `REFUNDED` when `newRefunded === capturedMinor`; in both cases the result keeps `capturedMinor` and has `refundedMinor: newRefunded` (the cumulative total).
- `{ type: "VOID" }`: valid ONLY from `PENDING` or `AUTHORIZED` -> `{ status: "VOIDED" }`.
- `REFUNDED` and `VOIDED` are terminal: every event throws.
- Amounts are integers in minor units; a non-integer, zero or negative `amountMinor` is invalid.
- Any illegal transition or invalid amount MUST throw `Error`.

## Example
`{ status: "PENDING", authorizedMinor: 1000 }` --AUTHORIZE--> `{ status: "AUTHORIZED", authorizedMinor: 1000 }` --CAPTURE 800--> `{ status: "CAPTURED", capturedMinor: 800, refundedMinor: 0 }` --REFUND 300--> `{ status: "CAPTURED", capturedMinor: 800, refundedMinor: 300 }` --REFUND 500--> `{ status: "REFUNDED", capturedMinor: 800, refundedMinor: 800 }`. From `{ status: "CAPTURED", capturedMinor: 1000, refundedMinor: 600 }`, `REFUND 500` throws; `CAPTURE` and `VOID` throw.

# Task ts_05: Payment Checkout Discriminated-Union FSM (TypeScript)

## Problem Statement
Implement `transitionPayment(state: PaymentState, event: PaymentEvent): PaymentState`:
States:
- `{ status: "PENDING"; authorizedMinor: number }`
- `{ status: "AUTHORIZED"; authorizedMinor: number }`
- `{ status: "CAPTURED"; capturedMinor: number; refundedMinor: number }`
- `{ status: "REFUNDED"; capturedMinor: number; refundedMinor: number }`
- `{ status: "VOIDED" }`

Events:
- `{ type: "AUTHORIZE" }`: valid ONLY from `PENDING` -> `AUTHORIZED`.
- `{ type: "CAPTURE"; amountMinor: number }`: valid ONLY from `AUTHORIZED` where `0 < amountMinor <= authorizedMinor` -> `CAPTURED` (`refundedMinor: 0`). Never allows duplicate capture!
- `{ type: "REFUND"; amountMinor: number }`: valid ONLY from `CAPTURED` where `0 < amountMinor` and `refundedMinor + amountMinor <= capturedMinor` -> stays `CAPTURED` if partial, transitions to `REFUNDED` when `newRefunded === capturedMinor`.
- `{ type: "VOID" }`: valid ONLY from `PENDING` or `AUTHORIZED` -> `VOIDED`.
- Any illegal transition or invalid amount MUST throw `Error`.

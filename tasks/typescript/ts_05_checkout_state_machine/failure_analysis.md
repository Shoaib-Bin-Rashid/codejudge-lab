# Failure Analysis — ts_05_checkout_state_machine

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
1. Checks only `event.amountMinor <= state.capturedMinor` instead of `state.refundedMinor + event.amountMinor <= state.capturedMinor`, permitting attackers to refund more than the captured payment across multiple partial refunds.
2. Allows `VOID` from `CAPTURED` state.

## Why Naive Tests Miss It
- Happy-path authorize -> capture -> single/exact refund, duplicate capture, and void-from-pending tests all pass (`6/8` tests pass).

## Failing Benchmark Tests
- `blocks cumulative partial over-refund exceeding capturedMinor`
- `blocks voiding a captured payment`

## Engineering Fix
Use an exhaustive discriminated-union `switch` checking `state.refundedMinor + event.amountMinor <= state.capturedMinor` and restricting `VOID` strictly to `PENDING | AUTHORIZED`.

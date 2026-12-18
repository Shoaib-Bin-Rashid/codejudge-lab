# Failure Analysis — ts_05_checkout_state_machine

`flawed_subtle.ts` validates only `event.amountMinor <= state.capturedMinor` instead of `state.refundedMinor + event.amountMinor <= state.capturedMinor` (allowing attackers to refund 2x the captured amount across two partial refunds) and permits `VOID` after `CAPTURED`.

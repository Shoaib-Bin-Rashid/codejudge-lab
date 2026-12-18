# Grading Rubric — ts_05_checkout_state_machine (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Cumulative partial refund cap | 35 | Enforces `state.refundedMinor + event.amountMinor <= state.capturedMinor` |
| Legal transition matrix | 40 | Blocks duplicate `CAPTURE`, blocks `VOID` after `CAPTURED`, enforces terminal states |
| Amount & integer validation | 25 | Rejects non-positive/unsafe amounts and over-captures |

**Fail-Closed Rule:** Permitting cumulative over-refunds (financial loss) caps score at <= 40/100.

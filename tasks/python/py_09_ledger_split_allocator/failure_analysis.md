# Failure Analysis — py_09_ledger_split_allocator

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
Uses floating-point `round(total_minor * (w / w_sum))`, which breaks money conservation (`33 + 33 + 33 = 99 != 100`), and loses precision on 64-bit amounts (`10**18 + 1`). It has no largest-remainder or tie-break step at all; the tie-break test `test_tie_breaks_by_higher_weight_then_id` still passes because rounding happens to produce the expected split for that input.

## Failing Benchmark Tests
- `test_exact_conservation_three_way_split`
- `test_largest_remainder_beats_lexicographic`
- `test_negative_refund_allocation_symmetric`
- `test_large_amount_no_float_precision_loss`

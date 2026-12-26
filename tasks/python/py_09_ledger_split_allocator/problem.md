# Task py_09: Exact Integer Minor-Unit Weighted Allocator (Hamilton / Largest Remainder)

## Problem Statement
Splitting financial amounts (e.g. `100` cents across 3 participants) with floating-point math loses or
creates pennies (`33 + 33 + 33 = 99`).

Implement `allocate_minor_units(total_minor: int, weights: dict[str, int]) -> dict[str, int]`:
- `total_minor` is an integer (may be `0`, positive, OR negative for refunds/credits!).
- `weights` maps `participant_id -> non-negative int weight`.
- Validation: raise `ValueError` if `weights` is empty, any weight `< 0`, or `sum(weights.values()) == 0`.
- **Exact Conservation Invariant:** `sum(result.values()) == total_minor` MUST ALWAYS hold.
- **Zero-Weight Rule:** Any participant with `weight == 0` MUST receive `0`.
- The result has exactly the keys of `weights` (zero-weight participants included), with `int` values.
- **Largest Remainder (Hamilton) Allocation:**
  - Work on `abs(total_minor)` with exact integer division `base_i = (abs_total * w_i) // W` and exact remainder `rem_i = (abs_total * w_i) % W`.
  - Distribute the leftover `R = abs_total - sum(base_i)` units (+1 each) to the `R` participants with the largest `rem_i`.
  - **Deterministic Tie-Breaking:** If two participants have identical `rem_i`, break ties by **higher weight `w_i` first**, then **lexicographically smallest `participant_id`**.
  - Re-apply the sign of `total_minor` (`-val` if `total_minor < 0`).

## Examples
```python
allocate_minor_units(100, {"b": 1, "a": 1, "c": 1})   # {"a": 34, "b": 33, "c": 33}  (equal remainder and weight -> smallest id)
allocate_minor_units(2, {"small": 1, "big": 3})       # {"small": 0, "big": 2}        (equal remainder -> higher weight)
allocate_minor_units(-7, {"x": 3, "y": 1, "z": 0})    # {"x": -5, "y": -2, "z": 0}
```

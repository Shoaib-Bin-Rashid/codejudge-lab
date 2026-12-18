# Grading Rubric — cpp_02_fixed_point_money (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| UB-free 64-bit overflow detection | 40 | `safe_add` and `safe_mul` detect overflow (including `INT64_MIN * -1`) without signed overflow UB |
| Exact Banker's rounding (`div_half_even`) | 35 | Ties round to nearest even integer symmetrically for positive and negative quotients |
| Full 64-bit precision preservation | 25 | Avoids 53-bit IEEE-754 `double` precision truncation for values above `2^53` |

**Fail-Closed Rule:** Relying on signed integer overflow UB or losing precision via `double` in monetary division caps score at <= 50/100.

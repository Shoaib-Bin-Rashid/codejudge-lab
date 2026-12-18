# Failure Analysis — cpp_08_bitmask_permission_arbiter

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
1. Folds rules sequentially (`if (allow) eff |= mask; else eff &= ~mask`), allowing `{DENY DELETE, ALLOW READ|WRITE|DELETE}` to grant `DELETE`.
2. Implements `has_all()` via `(effective & required) != 0`, authorizing callers who hold only 1 of N required permissions.

## Why Naive Tests Miss It
- When `ALLOW` precedes `DENY` or single-bit permissions are tested, everything appears correct (`5/7` checks pass).

## Failing Benchmark Checks
- `deny_before_allow_still_dominates`
- `has_all_rejects_partial_overlap`

## Engineering Fix
Accumulate `allow_union` and `deny_union` separately, compute `(allow_union & ~deny_union) & tenant_ceiling_mask`, and verify `(effective & required) == required`.

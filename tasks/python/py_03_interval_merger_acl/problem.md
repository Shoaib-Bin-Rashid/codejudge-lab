# Task py_03: Port-Range ACL Interval Merger with Explicit Deny Precedence

## Problem Statement
Given a list of inclusive integer port-range rules `(action, start, end)` where `action` is `"ALLOW"`
or `"DENY"` and `0 <= start <= end <= 65535`, compute the minimal sorted list of disjoint inclusive
`(start, end)` ranges that are **effectively allowed**.

## Semantics
- **Explicit Deny Dominance:** If ANY `"DENY"` rule covers a port, that port is DENIED regardless of rule order.
- **Adjacent Merging:** Contiguous allowed intervals (e.g., `(80, 80)` and `(81, 82)`) MUST be merged into `(80, 82)`.
- **Validation:** Raise `ValueError` if `action not in {"ALLOW", "DENY"}` or `not (0 <= start <= end <= 65535)`.

Implement `resolve_allowed_ports(rules: list[tuple[str, int, int]]) -> list[tuple[int, int]]`.

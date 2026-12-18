# Grading Rubric — cpp_08_bitmask_permission_arbiter (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Order-independent explicit-deny dominance | 45 | Any bit in any `DENY` rule stays denied even if a later `ALLOW` rule includes it |
| Tenant ceiling boundary | 25 | Effective permissions are always masked by `tenant_ceiling_mask` |
| Exact `has_all()` semantics | 30 | Returns true iff `(effective & required) == required` (never partial bit overlap) |

**Fail-Closed Rule:** Allowing a later `ALLOW` rule to override a `DENY` rule or permitting partial permission overlap caps score at <= 40/100.

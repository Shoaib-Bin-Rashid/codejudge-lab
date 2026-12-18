# Task cpp_08: Bitmask Permission Arbiter with Explicit-Deny Dominance (C++17)

## Problem Statement
Given a vector of `Rule { bool is_allow; uint32_t mask; }` representing inherited role permissions:
Implement `uint32_t resolve_permissions(const std::vector<Rule>& rules, uint32_t tenant_ceiling_mask)`:
- Any bit allowed by at least one `ALLOW` rule AND NOT denied by ANY `DENY` rule AND permitted by `tenant_ceiling_mask` is set in the result.
- **Explicit-Deny Dominance:** A `DENY` bit ALWAYS overrides any `ALLOW` bit, regardless of whether `ALLOW` appears before or after `DENY` in `rules`.
- **Tenant Ceiling Boundary:** No bit outside `tenant_ceiling_mask` may EVER be granted (even if explicitly allowed).
- Also implement `bool has_all(uint32_t effective, uint32_t required)` returning `true` iff `(effective & required) == required`.

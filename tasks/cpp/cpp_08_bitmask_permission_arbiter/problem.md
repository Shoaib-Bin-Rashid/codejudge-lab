# Task cpp_08: Bitmask Permission Arbiter with Explicit-Deny Dominance (C++17)

## Problem Statement
Header-only, global namespace; the header must include `<cstdint>` so that `uint32_t` is usable unqualified by callers. Define `struct Rule { bool is_allow; uint32_t mask; };` as a plain aggregate with exactly these two fields in this order (it is brace-initialized as `Rule{is_allow, mask}`; `is_allow == false` means a `DENY` rule). Given a vector of `Rule` representing inherited role permissions:
Implement `uint32_t resolve_permissions(const std::vector<Rule>& rules, uint32_t tenant_ceiling_mask)`:
- Any bit allowed by at least one `ALLOW` rule AND NOT denied by ANY `DENY` rule AND permitted by `tenant_ceiling_mask` is set in the result.
- **Explicit-Deny Dominance:** A `DENY` bit ALWAYS overrides any `ALLOW` bit, regardless of whether `ALLOW` appears before or after `DENY` in `rules`.
- **Tenant Ceiling Boundary:** No bit outside `tenant_ceiling_mask` may EVER be granted (even if explicitly allowed).
- Equivalently: result = `(OR of all ALLOW masks) & ~(OR of all DENY masks) & tenant_ceiling_mask`. An empty rule list yields `0`.
- Also implement `bool has_all(uint32_t effective, uint32_t required)` returning `true` iff `(effective & required) == required`. (so `has_all(x, 0)` is `true` for any `x`).

## Example
With `READ = 1`, `WRITE = 2`, `DELETE = 4`: `resolve_permissions({{false, DELETE}, {true, READ | WRITE | DELETE}}, 0xFF)` -> `3`; `resolve_permissions({{true, READ | WRITE | DELETE}}, READ | DELETE)` -> `5`; `has_all(READ, READ | WRITE)` -> `false`.

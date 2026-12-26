# Task ts_07: Multi-Tenant RBAC/ABAC Policy Evaluator (TypeScript)

## Problem Statement
Implement and export (named export) `canAccessResource(actor: Actor, action: Action, resource: Resource): boolean` (never throws; anything not explicitly permitted returns `false`):
- `Actor`: `{ userId: string; tenantId: string; role: "member" | "tenant_admin" | "platform_auditor"; suspended?: boolean }`
- `Action`: `"read" | "write" | "delete"`
- `Resource`: `{ id: string; tenantId: string; ownerId: string; archived?: boolean }`

## Authorization Invariants (Fail-Closed)
1. **Suspended Block:** If `actor.suspended === true`, ALWAYS return `false`.
   - **Empty identifiers:** if `actor.userId`, `actor.tenantId` or `resource.tenantId` is an empty string, return `false` for every role and action.
2. **Strict Tenant Isolation:**
   - `member` and `tenant_admin` can ONLY access resources where `actor.tenantId === resource.tenantId` (and both are non-empty!). A `tenant_admin` of Tenant A MUST NEVER access Tenant B's resources!
   - `platform_auditor` may ONLY perform `"read"`, and may do so on resources of any tenant (its own `tenantId` need not match); `"write"` and `"delete"` MUST return `false`.
3. **Archived Immutability:** If `resource.archived === true`, `"write"` and `"delete"` MUST return `false` for ALL roles (`"read"` remains allowed if tenant/role permits).
4. **Role Matrix (within same tenant, non-archived):**
   - `tenant_admin`: `"read"`, `"write"`, `"delete"` on any resource in their tenant.
   - `member`: `"read"` on any resource in their tenant; `"write"` and `"delete"` ONLY if `resource.ownerId === actor.userId`.

## Examples
With `resA = { id: "r1", tenantId: "tA", ownerId: "u1" }` and `resB = { id: "r2", tenantId: "tB", ownerId: "u2" }`:
- `tenant_admin` of `tA`: `delete` on `resA` -> `true`; `read` on `resB` -> `false`; `write` on `{ ...resA, archived: true }` -> `false`, `read` on it -> `true`.
- `member` `u3` of `tA`: `read` on `resA` -> `true`, `write` on `resA` -> `false`; `member` `u1` of `tA`: `write` on `resA` -> `true`; `member` `u2` of `tA`: `write` on `resB` -> `false`.
- `platform_auditor` with `tenantId: "platform"`: `read` on `resB` -> `true`, `write` on `resB` -> `false`.

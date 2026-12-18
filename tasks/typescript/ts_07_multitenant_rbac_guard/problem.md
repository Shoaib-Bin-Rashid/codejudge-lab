# Task ts_07: Multi-Tenant RBAC/ABAC Policy Evaluator (TypeScript)

## Problem Statement
Implement `canAccessResource(actor: Actor, action: Action, resource: Resource): boolean`:
- `Actor`: `{ userId: string; tenantId: string; role: "member" | "tenant_admin" | "platform_auditor"; suspended?: boolean }`
- `Action`: `"read" | "write" | "delete"`
- `Resource`: `{ id: string; tenantId: string; ownerId: string; archived?: boolean }`

## Authorization Invariants (Fail-Closed)
1. **Suspended Block:** If `actor.suspended === true`, ALWAYS return `false`.
2. **Strict Tenant Isolation:**
   - `member` and `tenant_admin` can ONLY access resources where `actor.tenantId === resource.tenantId` (and both are non-empty!). A `tenant_admin` of Tenant A MUST NEVER access Tenant B's resources!
   - `platform_auditor` may ONLY perform `"read"` across tenants; `"write"` and `"delete"` MUST return `false`.
3. **Archived Immutability:** If `resource.archived === true`, `"write"` and `"delete"` MUST return `false` for ALL roles (`"read"` remains allowed if tenant/role permits).
4. **Role Matrix (within same tenant, non-archived):**
   - `tenant_admin`: `"read"`, `"write"`, `"delete"` on any resource in their tenant.
   - `member`: `"read"` on any resource in their tenant; `"write"` and `"delete"` ONLY if `resource.ownerId === actor.userId`.

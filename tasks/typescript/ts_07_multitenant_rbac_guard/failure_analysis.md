# Failure Analysis — ts_07_multitenant_rbac_guard

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
Short-circuits `if (actor.role === "tenant_admin") return true` at line 1 before validating `actor.tenantId === resource.tenantId`, `actor.suspended`, or `resource.archived`.

## Why Naive Tests Miss It
- Same-tenant admin actions, normal member ownership checks, and cross-tenant member checks pass (`4/8` tests pass).

## Failing Benchmark Tests
- `blocks tenant_admin cross-tenant IDOR/BOLA access`
- `blocks suspended users regardless of role`
- `blocks mutations on archived resources even for tenant_admin`
- `fails closed on empty tenantId`

## Engineering Fix
Enforce global fail-closed guards first (suspended, non-empty IDs, archived mutation block), handle `platform_auditor` read-only explicitly, then require `actor.tenantId === resource.tenantId` before evaluating `tenant_admin` or `member` privileges.

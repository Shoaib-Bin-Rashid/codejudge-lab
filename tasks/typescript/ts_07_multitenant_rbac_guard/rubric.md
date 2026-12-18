# Grading Rubric — ts_07_multitenant_rbac_guard (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Strict tenant isolation (BOLA/IDOR defense) | 40 | `tenant_admin` and `member` can never access resources belonging to another tenant |
| Suspended-account fail-closed check | 25 | `actor.suspended === true` always returns `false` before any role check |
| Archived-resource immutability | 20 | Blocks `write` and `delete` on archived resources across all roles |
| Auditor read-only & empty-ID guard | 15 | `platform_auditor` limited to `read`; empty tenant/user IDs fail closed |

**Fail-Closed Rule:** Any cross-tenant admin bypass caps score at <= 30/100.

# Grading Rubric — cpp_05_trie_prefix_router (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Strict `/` segment boundary enforcement | 45 | `/api` matches `/api` and `/api/v1`, never `/apiv2` or `/api-admin` |
| Longest-prefix resolution & fallback | 35 | Returns most specific matching ancestor route (or root `"/"`) |
| Normalization & unmatched handling | 20 | Strips trailing slashes cleanly; returns `""` when no prefix matches |

**Fail-Closed Rule:** Partial-segment prefix confusion (e.g., `/admin-public` matching `/admin`) caps score at <= 45/100 due to auth-middleware bypass risk.

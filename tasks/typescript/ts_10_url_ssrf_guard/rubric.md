# Grading Rubric — ts_10_url_ssrf_guard (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| IPv4-mapped IPv6 bypass defense | 35 | Blocks `[::ffff:127.0.0.1]` / `[::ffff:7f00:1]` and `[::ffff:169.254.169.254]` |
| Full RFC 1918 / IMDS / IPv6 ULA/link-local | 30 | Blocks `172.16.0.0/12`, `fe80::/10`, `fc00::/7`, `::1`, `169.254.0.0/16` |
| Credentials & `.localhost` rejection | 20 | Rejects `user:pass@` URLs and `*.localhost` |
| Scheme & public-URL preservation | 15 | Allows valid public HTTP(S) including `172.32.0.1` |

**Fail-Closed Rule:** Allowing `[::ffff:169.254.169.254]` cloud IMDS SSRF bypass caps score at <= 35/100.

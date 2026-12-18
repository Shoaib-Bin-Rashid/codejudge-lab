# Grading Rubric — ts_06_pagination_cursor_codec (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Cryptographic MAC & constant-time compare | 45 | Signs Base64URL body with HMAC-SHA256 and verifies via `crypto.timingSafeEqual` |
| Sort-key binding enforcement | 25 | Rejects cursors replayed against a different `expectedSortKey` |
| Format & error handling | 30 | Produces URL-safe tokens; rejects malformed/truncated tokens and empty secrets |

**Fail-Closed Rule:** Treating raw Base64URL encoding as tamper-proof caps score at <= 35/100.

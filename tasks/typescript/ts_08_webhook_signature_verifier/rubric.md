# Grading Rubric — ts_08_webhook_signature_verifier (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Symmetric replay window (`Math.abs(now - t)`) | 35 | Rejects both stale replays and far-future timestamps |
| Multi-`v1` key-rotation support | 25 | Validates against ALL `v1` entries in header |
| Constant-time HMAC comparison & integer `t` | 25 | Uses `timingSafeEqual` and strict integer timestamp regex |
| Boundary & empty-secret validation | 15 | Handles exact boundary and rejects blank secrets |

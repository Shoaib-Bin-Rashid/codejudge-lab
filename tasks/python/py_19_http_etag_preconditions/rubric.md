# Grading Rubric — py_19_http_etag_preconditions (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| RFC 9110 strong vs. weak comparison | 35 | Weak ETags (`W/"..."`) ALWAYS fail `strong_match` and `If-Match` |
| Method-aware `If-None-Match` status | 30 | Returns `304` on `GET`/`HEAD` and `412` on unsafe methods (`PUT`/`POST`/`PATCH`/`DELETE`) |
| Quote-safe comma list parsing | 20 | Handles commas embedded inside quoted opaque tags (`"a,b"`) |
| Wildcard & precedence rules | 15 | Evaluates `If-Match` before `If-None-Match`; handles `*` on missing resources |

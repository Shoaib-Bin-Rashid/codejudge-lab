# Grading Rubric — ts_11_json_patch_rfc6902 (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Atomicity & deep immutability | 35 | Failed later op leaves caller `doc` completely untouched |
| Prototype pollution block | 30 | Rejects `__proto__`, `constructor`, `prototype` in any pointer segment |
| RFC 6901 unescape order (`~1` before `~0`) | 15 | Correctly maps `~01` -> `~1` rather than `/` |
| Strict `replace`/`remove`/`test` semantics | 20 | Rejects missing keys and compares objects structurally |

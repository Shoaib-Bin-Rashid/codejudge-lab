# Grading Rubric — ts_04_query_filter_compiler (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Prototype-gadget key blocklist | 40 | Explicitly rejects `__proto__`, `constructor`, and `prototype` segments |
| Own-property-only traversal | 40 | Uses `Object.prototype.hasOwnProperty.call` / `Object.hasOwn`, blocking `toString` and missing-key `undefined` |
| Path & falsy value handling | 20 | Rejects empty/malformed paths (`a..b`) while matching own falsy values (`0`, `false`, `""`) |

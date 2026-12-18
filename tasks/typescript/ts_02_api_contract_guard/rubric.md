# Grading Rubric — ts_02_api_contract_guard (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Strict unknown-key rejection | 30 | Rejects unexpected extra properties (prevents mass-assignment injection) |
| Safe positive integer strictness | 30 | Uses `typeof x === "number" && Number.isSafeInteger(x) && x > 0` (no coercion/floats) |
| Self-transfer & account validation | 20 | Rejects blank accounts and `fromAccount.trim() === toAccount.trim()` |
| Discriminated union & currency checks | 20 | Rejects non-objects, arrays, and unsupported currencies cleanly |

# Failure Analysis — ts_02_api_contract_guard

`flawed_subtle.ts` silently permits arbitrary unknown properties, coerces string `"100"` and float `10.5` via `Number()`, and permits self-transfers (`w1 -> w1`).

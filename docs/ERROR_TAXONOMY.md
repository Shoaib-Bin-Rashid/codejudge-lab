# Error Taxonomy — Subtle Failure Modes in AI-Generated Code

Every `flawed_subtle` candidate in CodeJudge-Lab represents a realistic failure pattern frequently observed in LLM-generated software patches: code that reads cleanly, passes standard happy-path checks, and violates an engineering invariant under boundary, adversarial, or concurrent conditions.

## Failure Categories

| Code | Category | Typical LLM Failure Pattern | Representative Tasks |
| :--- | :--- | :--- | :--- |
| **ERR-01** | **Idempotency & Sync Consistency** | Deduplicating by naive field equality instead of idempotency keys, or comparing ISO timestamps lexicographically across timezone offsets | `py_01`, `ts_01` |
| **ERR-02** | **Boundary & Off-by-One Logic** | Inclusive vs. exclusive interval checks, missing wrap-around modulo handling, or unsigned integer underflow on empty/expired windows | `py_03`, `py_10`, `cpp_01`, `cpp_06` |
| **ERR-03** | **Security & Input Sanitization** | Missing `alg: none` rejection, prefix-only path containment checks bypassing symlinks/`..`, missing whitespace-prefix CSV formula defense, prototype pollution on nested keys, cross-tenant IDOR | `py_05`, `py_08`, `py_13`, `ts_04`, `ts_07` |
| **ERR-04** | **Arithmetic & Precision Drift** | Floating-point rounding drift in currency splitting, silent 64-bit integer overflow, or wrong tie-breaking rounding modes | `py_09`, `cpp_02` |
| **ERR-05** | **State Machine & Concurrency Invariants** | Allowing multiple half-open probes in circuit breakers, caching rejected promises in singleflight coalescers, or permitting duplicate payment captures | `py_14`, `ts_03`, `ts_05` |
| **ERR-06** | **Protocol & Parser Robustness** | Infinite pointer loops in DNS label decompression, segment-boundary false matches in URL tries, or mutating caller inputs in config merges | `py_06`, `py_11`, `py_15`, `cpp_03`, `cpp_05`, `cpp_07` |
| **ERR-07** | **Cache, Scheduling & Eviction Bugs** | Refreshing LRU recency on peek/expired reads, unstable tie-breaking in DAG schedulers, or ignoring Retry-After caps/deadlines | `py_02`, `py_04`, `py_07`, `py_12`, `cpp_04`, `cpp_08`, `ts_02`, `ts_06` |

## Why Discriminative Testing Matters

Each benchmark task enforces a three-way verification gate:
1. **Reference Pass:** Confirms the specification is satisfiable and unambiguous.
2. **Valid Alternative Pass:** Confirms the test suite evaluates *observable contract behavior* rather than overfitting to internal variable names, data structures, or implementation choices.
3. **Flawed Candidate Catch:** Confirms the test suite actually detects the subtle failure mode instead of merely exercising happy paths.

# CodeJudge-Lab — Verified Benchmark Execution Report

- **Generated (UTC):** `2026-12-18 07:07:13 UTC`
- **Total Original Tasks:** `30`
- **Total Automated Tests (Reference Suite):** `246`
- **Total Candidate + Reference Runs:** `90` (`90/90` discriminative invariants verified)

## Language Breakdown

| Language | Tasks | Automated Tests | Verified Runs |
| :--- | ---: | ---: | ---: |
| `python` | 15 | 121 | 45/45 |
| `cpp` | 8 | 69 | 24/24 |
| `typescript` | 7 | 56 | 21/21 |

## Per-Task Verification Matrix

| Task ID | Lang | Reference (Expect PASS) | Valid Alt (Expect PASS) | Flawed Subtle (Expect FAIL) | Discriminative Valid? |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `cpp_01_ring_buffer` | `cpp` | PASS (11/11) | PASS (11/11) | CAUGHT (4 failed / 7 passed) | PASS |
| `cpp_02_fixed_point_money` | `cpp` | PASS (13/13) | PASS (13/13) | CAUGHT (5 failed / 8 passed) | PASS |
| `cpp_03_dns_label_parser` | `cpp` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `cpp_04_lru_evictor` | `cpp` | PASS (6/6) | PASS (6/6) | CAUGHT (3 failed / 3 passed) | PASS |
| `cpp_05_trie_prefix_router` | `cpp` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `cpp_06_rate_window_counter` | `cpp` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `cpp_07_ini_config_parser` | `cpp` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `cpp_08_bitmask_permission_arbiter` | `cpp` | PASS (7/7) | PASS (7/7) | CAUGHT (2 failed / 5 passed) | PASS |
| `py_01_idempotent_tx_sync` | `python` | PASS (9/9) | PASS (9/9) | CAUGHT (2 failed / 7 passed) | PASS |
| `py_02_token_bucket_rate_limiter` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (2 failed / 6 passed) | PASS |
| `py_03_interval_merger_acl` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `py_04_lru_ttl_cache` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (2 failed / 6 passed) | PASS |
| `py_05_jwt_claim_validator` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `py_06_semver_constraint_solver` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `py_07_dag_task_scheduler` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `py_08_csv_formula_sanitizer` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `py_09_ledger_split_allocator` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `py_10_log_anomaly_window` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `py_11_config_deep_merge` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `py_12_retry_backoff_budget` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `py_13_path_traversal_sandbox` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `py_14_circuit_breaker_fsm` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `py_15_diff_patch_applier` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `ts_01_lww_sync_engine` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `ts_02_api_contract_guard` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (5 failed / 3 passed) | PASS |
| `ts_03_async_request_coalescer` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `ts_04_query_filter_compiler` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `ts_05_checkout_state_machine` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (2 failed / 6 passed) | PASS |
| `ts_06_pagination_cursor_codec` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `ts_07_multitenant_rbac_guard` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |

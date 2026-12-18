# Candidate Solution Reviews Index (60 Evaluated Candidates)

Complete audit ledger of all **60 candidate implementations** (`30 valid_alt` + `30 flawed_subtle`) evaluated across all 30 tasks in CodeJudge-Lab.

- **Total Candidate Solutions Reviewed:** `60`
- **Valid Alternative Solutions Approved:** `30/30` (100% test pass rate — proving zero test overfitting)
- **Subtle Flawed Solutions Rejected:** `30/30` (100% caught on targeted edge-case tests while passing baseline happy paths)

| # | Task ID | Lang | Candidate Variant | Test Outcome | Verdict | Error Code | Root-Cause Review Summary |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | `cpp_01_ring_buffer` | `cpp` | `valid_alt` | PASS (11/11) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 2 | `cpp_01_ring_buffer` | `cpp` | `flawed_subtle` | FAIL (7P / 4F) | **REJECT** | `ERR-02` | Overwrite fails to advance head_; wrap-around at() clamps to index 0 |
| 3 | `cpp_02_fixed_point_money` | `cpp` | `valid_alt` | PASS (13/13) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 4 | `cpp_02_fixed_point_money` | `cpp` | `flawed_subtle` | FAIL (8P / 5F) | **REJECT** | `ERR-04` | Signed overflow UB; misses INT64_MIN*-1; double llround breaks Banker's rounding & 64-bit precision |
| 5 | `cpp_03_dns_label_parser` | `cpp` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 6 | `cpp_03_dns_label_parser` | `cpp` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-06` | Silently returns partial name on compression cycles/truncation; ignores reserved bits & 253-char cap |
| 7 | `cpp_04_lru_evictor` | `cpp` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 8 | `cpp_04_lru_evictor` | `cpp` | `flawed_subtle` | FAIL (3P / 3F) | **REJECT** | `ERR-07` | put() update omits MRU promotion; erase() leaks list node capacity |
| 9 | `cpp_05_trie_prefix_router` | `cpp` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 10 | `cpp_05_trie_prefix_router` | `cpp` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-06` | Character-prefix match violates '/' segment boundary (/admin-public matches /admin) |
| 11 | `cpp_06_rate_window_counter` | `cpp` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 12 | `cpp_06_rate_window_counter` | `cpp` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-02` | uint64_t underflow when ts_ms < window_ms wipes all valid events |
| 13 | `cpp_07_ini_config_parser` | `cpp` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 14 | `cpp_07_ini_config_parser` | `cpp` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-06` | Strips inline #/; comments inside double-quoted values; accepts unclosed quotes |
| 15 | `cpp_08_bitmask_permission_arbiter` | `cpp` | `valid_alt` | PASS (7/7) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 16 | `cpp_08_bitmask_permission_arbiter` | `cpp` | `flawed_subtle` | FAIL (5P / 2F) | **REJECT** | `ERR-07` | Sequential fold lets later ALLOW override DENY; has_all checks partial overlap |
| 17 | `py_01_idempotent_tx_sync` | `python` | `valid_alt` | PASS (9/9) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 18 | `py_01_idempotent_tx_sync` | `python` | `flawed_subtle` | FAIL (7P / 2F) | **REJECT** | `ERR-01` | Content-heuristic dedup drops equal-amount purchases; misses tombstone tie rule |
| 19 | `py_02_token_bucket_rate_limiter` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 20 | `py_02_token_bucket_rate_limiter` | `python` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-07` | Negative clock skew drains tokens; finite retry_after for impossible cost > capacity |
| 21 | `py_03_interval_merger_acl` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 22 | `py_03_interval_merger_acl` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-02` | Adjacent port ranges unmerged; off-by-one left-boundary DENY leaks denied port |
| 23 | `py_04_lru_ttl_cache` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 24 | `py_04_lru_ttl_cache` | `python` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-07` | Evicts live LRU before purging expired keys; peek() mutates recency |
| 25 | `py_05_jwt_claim_validator` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 26 | `py_05_jwt_claim_validator` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-03` | Substring aud bypass; skips RFC 7515 crit; accepts Python bool as exp; case-sensitive none |
| 27 | `py_06_semver_constraint_solver` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 28 | `py_06_semver_constraint_solver` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-06` | Lexicographic prerelease compare; broken ^0.x caret upper bound; missing prerelease opt-in guard |
| 29 | `py_07_dag_task_scheduler` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 30 | `py_07_dag_task_scheduler` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-07` | FIFO queue breaks newly unblocked priority preemption; duplicate deps inflate indegree |
| 31 | `py_08_csv_formula_sanitizer` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 32 | `py_08_csv_formula_sanitizer` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-03` | Leading whitespace bypasses formula guard; internal quotes not doubled per RFC 4180 |
| 33 | `py_09_ledger_split_allocator` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 34 | `py_09_ledger_split_allocator` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-04` | Float round() breaks money conservation and loses 64-bit precision |
| 35 | `py_10_log_anomaly_window` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 36 | `py_10_log_anomaly_window` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-02` | Assumes sorted input; window off-by-one width w+1; duplicate alert timestamps |
| 37 | `py_11_config_deep_merge` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 38 | `py_11_config_deep_merge` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-06` | Shallow copy mutates caller config in place; __delete__: False triggers deletion |
| 39 | `py_12_retry_backoff_budget` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 40 | `py_12_retry_backoff_budget` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-07` | 2.0**5000 OverflowError; sleeps up to timeout instead of fail-fast None; jitters Retry-After |
| 41 | `py_13_path_traversal_sandbox` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 42 | `py_13_path_traversal_sandbox` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-03` | Sibling-prefix startswith bypass; normpath symlink escape; Windows backslash bypass |
| 43 | `py_14_circuit_breaker_fsm` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 44 | `py_14_circuit_breaker_fsm` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-05` | Unlimited concurrent half-open probes; record_success fails to reset failure counter |
| 45 | `py_15_diff_patch_applier` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 46 | `py_15_diff_patch_applier` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-06` | No multi-hunk offset tracking; mutates original on partial failure; skips context check |
| 47 | `ts_01_lww_sync_engine` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 48 | `ts_01_lww_sync_engine` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-01` | Lexicographic ISO string compare breaks across timezone offsets; misses tombstone tie rule |
| 49 | `ts_02_api_contract_guard` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 50 | `ts_02_api_contract_guard` | `typescript` | `flawed_subtle` | FAIL (3P / 5F) | **REJECT** | `ERR-07` | Accepts unknown mass-assignment keys, float/string amounts, and self-transfers |
| 51 | `ts_03_async_request_coalescer` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 52 | `ts_03_async_request_coalescer` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-05` | Omits rejection cleanup, permanently poisoning key after one transient failure |
| 53 | `ts_04_query_filter_compiler` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 54 | `ts_04_query_filter_compiler` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-03` | Walks prototype chain (__proto__/constructor/toString) without own-property guard |
| 55 | `ts_05_checkout_state_machine` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 56 | `ts_05_checkout_state_machine` | `typescript` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-05` | Allows cumulative partial over-refund > capturedMinor and VOID after CAPTURED |
| 57 | `ts_06_pagination_cursor_codec` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 58 | `ts_06_pagination_cursor_codec` | `typescript` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-07` | Raw Base64URL with zero HMAC integrity check and no sortKey binding |
| 59 | `ts_07_multitenant_rbac_guard` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 60 | `ts_07_multitenant_rbac_guard` | `typescript` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-03` | tenant_admin short-circuits before tenantId, suspended, and archived checks (BOLA/IDOR) |

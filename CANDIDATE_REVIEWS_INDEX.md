# Candidate Solution Reviews Index (100 Evaluated Candidates)

Complete audit ledger of all **100 candidate implementations** (`50 valid_alt` + `50 flawed_subtle`) evaluated across all 50 tasks in CodeJudge-Lab.

- **Total Candidate Solutions Reviewed:** `100`
- **Valid Alternative Solutions Approved:** `50/50` (100% test pass rate — proving zero test overfitting)
- **Subtle Flawed Solutions Rejected:** `50/50` (100% caught on targeted edge-case tests while passing baseline happy paths)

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
| 17 | `cpp_09_utf8_validator` | `cpp` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 18 | `cpp_09_utf8_validator` | `cpp` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-03` | Validates continuation bit masks only, accepting overlong '/', UTF-16 surrogates, and >U+10FFFF |
| 19 | `cpp_10_interval_tree_overlap` | `cpp` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 20 | `cpp_10_interval_tree_overlap` | `cpp` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-02` | Sorts +1 before -1 on equal timestamps, falsely counting touching half-open intervals as overlap |
| 21 | `cpp_11_base64url_codec` | `cpp` | `valid_alt` | PASS (9/9) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 22 | `cpp_11_base64url_codec` | `cpp` | `flawed_subtle` | FAIL (7P / 2F) | **REJECT** | `ERR-03` | Ignores non-zero trailing pad bits, enabling RFC 4648 Section 3.5 token malleability |
| 23 | `cpp_12_slab_pool_allocator` | `cpp` | `valid_alt` | PASS (9/9) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 24 | `cpp_12_slab_pool_allocator` | `cpp` | `flawed_subtle` | FAIL (6P / 3F) | **REJECT** | `ERR-05` | Pushes deallocated slots without checking in-use state, causing double-free free-list corruption |
| 25 | `cpp_13_varint_leb128_codec` | `cpp` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 26 | `cpp_13_varint_leb128_codec` | `cpp` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-04` | Shifts 10th byte without validating <= 0x01, silently truncating 64-bit overflow |
| 27 | `cpp_14_bloom_filter_double_hash` | `cpp` | `valid_alt` | PASS (9/9) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 28 | `cpp_14_bloom_filter_double_hash` | `cpp` | `flawed_subtle` | FAIL (7P / 2F) | **REJECT** | `ERR-06` | Hashes NUL-terminated c_str() (truncating binary keys) and silently merges mismatched filter parameters |
| 29 | `cpp_15_monotonic_percentile_tracker` | `cpp` | `valid_alt` | PASS (11/11) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 30 | `cpp_15_monotonic_percentile_tracker` | `cpp` | `flawed_subtle` | FAIL (9P / 2F) | **REJECT** | `ERR-04` | Raw uint64_t accumulator overflows on large ns values; floor index shifts nearest-rank percentiles |
| 31 | `py_01_idempotent_tx_sync` | `python` | `valid_alt` | PASS (9/9) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 32 | `py_01_idempotent_tx_sync` | `python` | `flawed_subtle` | FAIL (7P / 2F) | **REJECT** | `ERR-01` | Content-heuristic dedup drops equal-amount purchases; misses tombstone tie rule |
| 33 | `py_02_token_bucket_rate_limiter` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 34 | `py_02_token_bucket_rate_limiter` | `python` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-07` | Negative clock skew drains tokens; finite retry_after for impossible cost > capacity |
| 35 | `py_03_interval_merger_acl` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 36 | `py_03_interval_merger_acl` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-02` | Adjacent port ranges unmerged; off-by-one left-boundary DENY leaks denied port |
| 37 | `py_04_lru_ttl_cache` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 38 | `py_04_lru_ttl_cache` | `python` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-07` | Evicts live LRU before purging expired keys; peek() mutates recency |
| 39 | `py_05_jwt_claim_validator` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 40 | `py_05_jwt_claim_validator` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-03` | Substring aud bypass; skips RFC 7515 crit; accepts Python bool as exp; case-sensitive none |
| 41 | `py_06_semver_constraint_solver` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 42 | `py_06_semver_constraint_solver` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-06` | Lexicographic prerelease compare; broken ^0.x caret upper bound; missing prerelease opt-in guard |
| 43 | `py_07_dag_task_scheduler` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 44 | `py_07_dag_task_scheduler` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-07` | FIFO queue breaks newly unblocked priority preemption; duplicate deps inflate indegree |
| 45 | `py_08_csv_formula_sanitizer` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 46 | `py_08_csv_formula_sanitizer` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-03` | Leading whitespace bypasses formula guard; internal quotes not doubled per RFC 4180 |
| 47 | `py_09_ledger_split_allocator` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 48 | `py_09_ledger_split_allocator` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-04` | Float round() breaks money conservation and loses 64-bit precision |
| 49 | `py_10_log_anomaly_window` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 50 | `py_10_log_anomaly_window` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-02` | Assumes sorted input; window off-by-one width w+1; duplicate alert timestamps |
| 51 | `py_11_config_deep_merge` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 52 | `py_11_config_deep_merge` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-06` | Shallow copy mutates caller config in place; __delete__: False triggers deletion |
| 53 | `py_12_retry_backoff_budget` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 54 | `py_12_retry_backoff_budget` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-07` | 2.0**5000 OverflowError; sleeps up to timeout instead of fail-fast None; jitters Retry-After |
| 55 | `py_13_path_traversal_sandbox` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 56 | `py_13_path_traversal_sandbox` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-03` | Sibling-prefix startswith bypass; normpath symlink escape; Windows backslash bypass |
| 57 | `py_14_circuit_breaker_fsm` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 58 | `py_14_circuit_breaker_fsm` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-05` | Unlimited concurrent half-open probes; record_success fails to reset failure counter |
| 59 | `py_15_diff_patch_applier` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 60 | `py_15_diff_patch_applier` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-06` | No multi-hunk offset tracking; mutates original on partial failure; skips context check |
| 61 | `py_16_merkle_tree_verifier` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 62 | `py_16_merkle_tree_verifier` | `python` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-03` | Omits 0x00/0x01 RFC 6962 domain separation, permitting internal-node second-preimage forgery |
| 63 | `py_17_cron_next_trigger` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 64 | `py_17_cron_next_trigger` | `python` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-02` | Uses AND instead of Vixie DOM/DOW OR semantics; 366-day cap fails Feb 29 leap year |
| 65 | `py_18_consistent_hash_ring` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 66 | `py_18_consistent_hash_ring` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-07` | get_nodes slices raw virtual slots without deduplicating physical host IDs |
| 67 | `py_19_http_etag_preconditions` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 68 | `py_19_http_etag_preconditions` | `python` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-06` | Strips W/ in strong_match (weak ETag passes If-Match); returns 304 on PUT; breaks quoted commas |
| 69 | `py_20_streaming_ndjson_framer` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 70 | `py_20_streaming_ndjson_framer` | `python` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-06` | Decodes TCP chunks per-chunk (crashes split UTF-8); checks max_line_bytes only after newline |
| 71 | `py_21_cidr_acl_firewall` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 72 | `py_21_cidr_acl_firewall` | `python` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-03` | Insertion-order first-match lets broad /8 allow shadow /32 deny; skips IPv4-mapped IPv6 normalization |
| 73 | `py_22_oauth_pkce_verifier` | `python` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 74 | `py_22_oauth_pkce_verifier` | `python` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-03` | Permits plain PKCE downgrade attack and fails to burn redeemed authorization codes against replay |
| 75 | `ts_01_lww_sync_engine` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 76 | `ts_01_lww_sync_engine` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-01` | Lexicographic ISO string compare breaks across timezone offsets; misses tombstone tie rule |
| 77 | `ts_02_api_contract_guard` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 78 | `ts_02_api_contract_guard` | `typescript` | `flawed_subtle` | FAIL (3P / 5F) | **REJECT** | `ERR-07` | Accepts unknown mass-assignment keys, float/string amounts, and self-transfers |
| 79 | `ts_03_async_request_coalescer` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 80 | `ts_03_async_request_coalescer` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-05` | Omits rejection cleanup, permanently poisoning key after one transient failure |
| 81 | `ts_04_query_filter_compiler` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 82 | `ts_04_query_filter_compiler` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-03` | Walks prototype chain (__proto__/constructor/toString) without own-property guard |
| 83 | `ts_05_checkout_state_machine` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 84 | `ts_05_checkout_state_machine` | `typescript` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-05` | Allows cumulative partial over-refund > capturedMinor and VOID after CAPTURED |
| 85 | `ts_06_pagination_cursor_codec` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 86 | `ts_06_pagination_cursor_codec` | `typescript` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-07` | Raw Base64URL with zero HMAC integrity check and no sortKey binding |
| 87 | `ts_07_multitenant_rbac_guard` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 88 | `ts_07_multitenant_rbac_guard` | `typescript` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-03` | tenant_admin short-circuits before tenantId, suspended, and archived checks (BOLA/IDOR) |
| 89 | `ts_08_webhook_signature_verifier` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 90 | `ts_08_webhook_signature_verifier` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-03` | Allows far-future timestamps, ignores multiple rotated v1 signatures, accepts float timestamps |
| 91 | `ts_09_sliding_window_semaphore` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 92 | `ts_09_sliding_window_semaphore` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-05` | Non-idempotent release inflates permits on double-release; LIFO pop starves early waiters |
| 93 | `ts_10_url_ssrf_guard` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 94 | `ts_10_url_ssrf_guard` | `typescript` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-03` | String prefix checks bypassed by IPv4-mapped IPv6 [::ffff:169.254.169.254], *.localhost, and creds |
| 95 | `ts_11_json_patch_rfc6902` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 96 | `ts_11_json_patch_rfc6902` | `typescript` | `flawed_subtle` | FAIL (1P / 7F) | **REJECT** | `ERR-03` | Mutates doc in-place (breaks rollback), allows __proto__ pollution, wrong ~0/~1 unescape order |
| 97 | `ts_12_event_bus_ordering` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 98 | `ts_12_event_bus_ordering` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-05` | Live-array splice skips next subscriber on self-unsubscribe; uncaught throw aborts remaining listeners |
| 99 | `ts_13_optimistic_concurrency_ledger` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 100 | `ts_13_optimistic_concurrency_ledger` | `typescript` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-05` | Hard-delete resets tombstone version to 0 (zombie resurrection); non-atomic batch leaves partial writes |

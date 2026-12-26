# Candidate Solution Reviews Index (200 Evaluated Candidates)

Complete audit ledger of all **200 candidate implementations** (`100 valid_alt` + `100 flawed_subtle`) evaluated across all 100 tasks in CodeJudge-Lab.

- **Total Candidate Solutions Reviewed:** `200`
- **Valid Alternative Solutions Approved:** `100/100` (100% test pass rate — proving zero test overfitting)
- **Subtle Flawed Solutions Rejected:** `100/100` (100% caught on targeted edge-case tests while passing baseline happy paths)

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
| 75 | `py_23_constant_time_hmac_verify` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 76 | `py_23_constant_time_hmac_verify` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | Prefix match with startswith() accepts a one-character signature; not constant time |
| 77 | `py_24_rfc3339_utc_parser` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 78 | `py_24_rfc3339_utc_parser` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | Timestamps without an offset are silently treated as UTC; lowercase z is rejected |
| 79 | `py_25_csv_formula_escape` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 80 | `py_25_csv_formula_escape` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | Misses formulas behind leading spaces and cells starting with tab or CR |
| 81 | `py_26_safe_path_join` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 82 | `py_26_safe_path_join` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | Normalizes the path but never checks it stays under base, so ../ escapes |
| 83 | `py_27_token_bucket_limiter` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 84 | `py_27_token_bucket_limiter` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-07` | Refill is not capped at capacity; backward clock and negative cost are accepted |
| 85 | `py_28_lru_cache_ttl` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 86 | `py_28_lru_cache_ttl` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-07` | get() does not refresh recency; entry is still live at the exact expiry instant |
| 87 | `py_29_semver_sort` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 88 | `py_29_semver_sort` | `python` | `flawed_subtle` | FAIL (3P / 3F) | **REJECT** | `ERR-06` | Ignores prerelease precedence and accepts leading zeros |
| 89 | `py_30_interval_merge` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 90 | `py_30_interval_merge` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-02` | Leaves touching intervals unmerged; keeps empty and accepts inverted intervals |
| 91 | `py_31_ipv4_private_filter` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 92 | `py_31_ipv4_private_filter` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | String-prefix check misses 172.16.0.0/12 and 169.254.0.0/16 and accepts invalid IPs |
| 93 | `py_32_json_depth_guard` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 94 | `py_32_json_depth_guard` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | max_depth is never enforced |
| 95 | `py_33_redact_bearer_tokens` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 96 | `py_33_redact_bearer_tokens` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | Replaces one literal token only; any other token or header casing leaks |
| 97 | `py_34_stable_dedupe_order` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 98 | `py_34_stable_dedupe_order` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-01` | Dict comprehension keeps the last duplicate instead of the first |
| 99 | `py_35_monotonic_seq_gap` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 100 | `py_35_monotonic_seq_gap` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-02` | Reports only the first missing number of each gap and assumes sorted input |
| 101 | `py_36_bounded_retry_backoff` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 102 | `py_36_bounded_retry_backoff` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-07` | Backoff is not capped at cap_ms; negative attempts are accepted |
| 103 | `py_37_sql_like_escape` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 104 | `py_37_sql_like_escape` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | Does not escape the escape character itself, so wildcards can be re-enabled |
| 105 | `py_38_slugify_ascii` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 106 | `py_38_slugify_ascii` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | Leaves punctuation, accents and repeated dashes in the slug |
| 107 | `py_39_fixed_point_cents` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 108 | `py_39_fixed_point_cents` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-04` | Float multiplication truncates 19.99 to 1998 cents; sub-cent input is accepted |
| 109 | `py_40_topological_kahn` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 110 | `py_40_topological_kahn` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-07` | Drops nodes in a cycle without an error; order is not lexicographic among ready nodes |
| 111 | `py_41_cidr_containment` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 112 | `py_41_cidr_containment` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | Compares text prefixes instead of network bits, so non-/24 masks match wrongly |
| 113 | `py_42_header_injection_guard` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 114 | `py_42_header_injection_guard` | `python` | `flawed_subtle` | FAIL (3P / 3F) | **REJECT** | `ERR-03` | Lets CR and NUL through and rewrites LF instead of rejecting the value |
| 115 | `py_43_pagination_cursor` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 116 | `py_43_pagination_cursor` | `python` | `flawed_subtle` | FAIL (1P / 5F) | **REJECT** | `ERR-02` | >= returns the cursor row twice; a next cursor is returned on the last page |
| 117 | `py_44_jwt_alg_none_guard` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 118 | `py_44_jwt_alg_none_guard` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | Blocks only lowercase none and never checks the allowed algorithm list |
| 119 | `py_45_env_kv_parser` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 120 | `py_45_env_kv_parser` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | Keeps quotes and padding; silently skips malformed lines |
| 121 | `py_46_histogram_percentile` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 122 | `py_46_histogram_percentile` | `python` | `flawed_subtle` | FAIL (5P / 1F) | **REJECT** | `ERR-04` | Uses a floored linear index instead of nearest rank; no input validation |
| 123 | `py_47_idempotency_key_store` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 124 | `py_47_idempotency_key_store` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-01` | Returns the stored result when the same key arrives with a different payload |
| 125 | `py_48_safe_yaml_scalar` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 126 | `py_48_safe_yaml_scalar` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | Does not recognize null, ~ or mixed-case booleans |
| 127 | `py_49_bounded_queue` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 128 | `py_49_bounded_queue` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-07` | When full, drops the newest item instead of evicting the oldest |
| 129 | `py_50_chunk_exact` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 130 | `py_50_chunk_exact` | `python` | `flawed_subtle` | FAIL (5P / 1F) | **REJECT** | `ERR-02` | Drops the trailing partial chunk |
| 131 | `py_51_clamp_range` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 132 | `py_51_clamp_range` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-04` | Accepts NaN and inverted bounds |
| 133 | `py_52_norm_header_keys` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 134 | `py_52_norm_header_keys` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | Header lookup is case-sensitive |
| 135 | `py_53_luhn_check` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 136 | `py_53_luhn_check` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | Sums the digits without doubling every second one |
| 137 | `py_54_hex_color_norm` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 138 | `py_54_hex_color_norm` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | Does not expand #abc shorthand or reject invalid colors |
| 139 | `py_55_safe_div_ratio` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 140 | `py_55_safe_div_ratio` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-04` | Inf and NaN operands pass through instead of returning the default |
| 141 | `py_56_csv_row_dict` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 142 | `py_56_csv_row_dict` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | zip() silently drops extra columns; duplicate headers overwrite each other |
| 143 | `py_57_word_freq_tiebreak` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 144 | `py_57_word_freq_tiebreak` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | Counts punctuation as part of words; ties are in input order, not alphabetical |
| 145 | `py_58_balanced_brackets` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 146 | `py_58_balanced_brackets` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | Compares bracket counts only, so wrong nesting order passes |
| 147 | `py_59_mask_email` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 148 | `py_59_mask_email` | `python` | `flawed_subtle` | FAIL (5P / 1F) | **REJECT** | `ERR-03` | Exposes a single-character local part; domain case and format are not handled |
| 149 | `py_60_flatten_dict` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 150 | `py_60_flatten_dict` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | Loses top-level scalars and flattens only two levels |
| 151 | `py_61_parse_range_header` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 152 | `py_61_parse_range_header` | `python` | `flawed_subtle` | FAIL (3P / 3F) | **REJECT** | `ERR-06` | Fails on suffix ranges and does not check bounds |
| 153 | `py_62_sanitize_filename` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 154 | `py_62_sanitize_filename` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | Leaves ../ and path separators in the name |
| 155 | `py_63_rle_codec` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 156 | `py_63_rle_codec` | `python` | `flawed_subtle` | FAIL (1P / 5F) | **REJECT** | `ERR-02` | Never emits the final run |
| 157 | `py_64_moving_avg` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 158 | `py_64_moving_avg` | `python` | `flawed_subtle` | FAIL (2P / 4F) | **REJECT** | `ERR-02` | Off-by-one omits the last window |
| 159 | `py_65_binary_search_left` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 160 | `py_65_binary_search_left` | `python` | `flawed_subtle` | FAIL (5P / 1F) | **REJECT** | `ERR-02` | Returns any matching index, not the leftmost |
| 161 | `py_66_parse_bool_env` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 162 | `py_66_parse_bool_env` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-06` | bool('false') is True, so every non-empty string enables the flag |
| 163 | `py_67_canonical_query_str` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 164 | `py_67_canonical_query_str` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | Parameters are neither sorted nor percent-encoded |
| 165 | `py_68_redact_ipv4` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 166 | `py_68_redact_ipv4` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-03` | Redacts one hardcoded address only |
| 167 | `py_69_validate_port` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 168 | `py_69_validate_port` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-02` | Accepts 0, 99999 and the boolean True |
| 169 | `py_70_retry_jitter_bounds` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 170 | `py_70_retry_jitter_bounds` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-02` | Accepts pct above 1 and a negative base, giving negative delays |
| 171 | `py_71_unique_sorted_tags` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 172 | `py_71_unique_sorted_tags` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-01` | No trimming or lowercasing, so equivalent tags are kept as separate entries |
| 173 | `py_72_diff_dict_keys` | `python` | `valid_alt` | PASS (6/6) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 174 | `py_72_diff_dict_keys` | `python` | `flawed_subtle` | FAIL (4P / 2F) | **REJECT** | `ERR-01` | Always reports no changed values |
| 175 | `ts_01_lww_sync_engine` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 176 | `ts_01_lww_sync_engine` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-01` | Lexicographic ISO string compare breaks across timezone offsets; misses tombstone tie rule |
| 177 | `ts_02_api_contract_guard` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 178 | `ts_02_api_contract_guard` | `typescript` | `flawed_subtle` | FAIL (3P / 5F) | **REJECT** | `ERR-07` | Accepts unknown mass-assignment keys, float/string amounts, and self-transfers |
| 179 | `ts_03_async_request_coalescer` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 180 | `ts_03_async_request_coalescer` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-05` | Omits rejection cleanup, permanently poisoning key after one transient failure |
| 181 | `ts_04_query_filter_compiler` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 182 | `ts_04_query_filter_compiler` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-03` | Walks prototype chain (__proto__/constructor/toString) without own-property guard |
| 183 | `ts_05_checkout_state_machine` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 184 | `ts_05_checkout_state_machine` | `typescript` | `flawed_subtle` | FAIL (6P / 2F) | **REJECT** | `ERR-05` | Allows cumulative partial over-refund > capturedMinor and VOID after CAPTURED |
| 185 | `ts_06_pagination_cursor_codec` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 186 | `ts_06_pagination_cursor_codec` | `typescript` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-07` | Raw Base64URL with zero HMAC integrity check and no sortKey binding |
| 187 | `ts_07_multitenant_rbac_guard` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 188 | `ts_07_multitenant_rbac_guard` | `typescript` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-03` | tenant_admin short-circuits before tenantId, suspended, and archived checks (BOLA/IDOR) |
| 189 | `ts_08_webhook_signature_verifier` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 190 | `ts_08_webhook_signature_verifier` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-03` | Allows far-future timestamps, ignores multiple rotated v1 signatures, accepts float timestamps |
| 191 | `ts_09_sliding_window_semaphore` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 192 | `ts_09_sliding_window_semaphore` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-05` | Non-idempotent release inflates permits on double-release; LIFO pop starves early waiters |
| 193 | `ts_10_url_ssrf_guard` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 194 | `ts_10_url_ssrf_guard` | `typescript` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-03` | String prefix checks bypassed by IPv4-mapped IPv6 [::ffff:169.254.169.254], *.localhost, and creds |
| 195 | `ts_11_json_patch_rfc6902` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 196 | `ts_11_json_patch_rfc6902` | `typescript` | `flawed_subtle` | FAIL (1P / 7F) | **REJECT** | `ERR-03` | Mutates doc in-place (breaks rollback), allows __proto__ pollution, wrong ~0/~1 unescape order |
| 197 | `ts_12_event_bus_ordering` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 198 | `ts_12_event_bus_ordering` | `typescript` | `flawed_subtle` | FAIL (5P / 3F) | **REJECT** | `ERR-05` | Live-array splice skips next subscriber on self-unsubscribe; uncaught throw aborts remaining listeners |
| 199 | `ts_13_optimistic_concurrency_ledger` | `typescript` | `valid_alt` | PASS (8/8) | **APPROVE** | `—` | Distinct valid algorithm/structure passes all contract & edge-case checks |
| 200 | `ts_13_optimistic_concurrency_ledger` | `typescript` | `flawed_subtle` | FAIL (4P / 4F) | **REJECT** | `ERR-05` | Hard-delete resets tombstone version to 0 (zombie resurrection); non-atomic batch leaves partial writes |

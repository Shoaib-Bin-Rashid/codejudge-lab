# CodeJudge-Lab — Verified Benchmark Execution Report

- **Generated (UTC):** `2026-12-26 10:39:16 UTC`
- **Total Original Tasks:** `100`
- **Total Automated Tests (Reference Suite):** `712`
- **Total Candidate + Reference Runs:** `300` (`300/300` discriminative invariants verified)

## Language Breakdown

| Language | Tasks | Automated Tests | Verified Runs |
| :--- | ---: | ---: | ---: |
| `python` | 72 | 477 | 216/216 |
| `cpp` | 15 | 131 | 45/45 |
| `typescript` | 13 | 104 | 39/39 |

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
| `cpp_09_utf8_validator` | `cpp` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `cpp_10_interval_tree_overlap` | `cpp` | PASS (8/8) | PASS (8/8) | CAUGHT (2 failed / 6 passed) | PASS |
| `cpp_11_base64url_codec` | `cpp` | PASS (9/9) | PASS (9/9) | CAUGHT (2 failed / 7 passed) | PASS |
| `cpp_12_slab_pool_allocator` | `cpp` | PASS (9/9) | PASS (9/9) | CAUGHT (3 failed / 6 passed) | PASS |
| `cpp_13_varint_leb128_codec` | `cpp` | PASS (8/8) | PASS (8/8) | CAUGHT (2 failed / 6 passed) | PASS |
| `cpp_14_bloom_filter_double_hash` | `cpp` | PASS (9/9) | PASS (9/9) | CAUGHT (2 failed / 7 passed) | PASS |
| `cpp_15_monotonic_percentile_tracker` | `cpp` | PASS (11/11) | PASS (11/11) | CAUGHT (2 failed / 9 passed) | PASS |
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
| `py_16_merkle_tree_verifier` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (2 failed / 6 passed) | PASS |
| `py_17_cron_next_trigger` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (2 failed / 6 passed) | PASS |
| `py_18_consistent_hash_ring` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `py_19_http_etag_preconditions` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `py_20_streaming_ndjson_framer` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (2 failed / 6 passed) | PASS |
| `py_21_cidr_acl_firewall` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `py_22_oauth_pkce_verifier` | `python` | PASS (8/8) | PASS (8/8) | CAUGHT (2 failed / 6 passed) | PASS |
| `py_23_constant_time_hmac_verify` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_24_rfc3339_utc_parser` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_25_csv_formula_escape` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_26_safe_path_join` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_27_token_bucket_limiter` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_28_lru_cache_ttl` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_29_semver_sort` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (3 failed / 3 passed) | PASS |
| `py_30_interval_merge` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_31_ipv4_private_filter` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_32_json_depth_guard` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_33_redact_bearer_tokens` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_34_stable_dedupe_order` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_35_monotonic_seq_gap` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_36_bounded_retry_backoff` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_37_sql_like_escape` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_38_slugify_ascii` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_39_fixed_point_cents` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_40_topological_kahn` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_41_cidr_containment` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_42_header_injection_guard` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (3 failed / 3 passed) | PASS |
| `py_43_pagination_cursor` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (5 failed / 1 passed) | PASS |
| `py_44_jwt_alg_none_guard` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_45_env_kv_parser` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_46_histogram_percentile` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (1 failed / 5 passed) | PASS |
| `py_47_idempotency_key_store` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_48_safe_yaml_scalar` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_49_bounded_queue` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_50_chunk_exact` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (1 failed / 5 passed) | PASS |
| `py_51_clamp_range` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_52_norm_header_keys` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_53_luhn_check` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_54_hex_color_norm` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_55_safe_div_ratio` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_56_csv_row_dict` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_57_word_freq_tiebreak` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_58_balanced_brackets` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_59_mask_email` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (1 failed / 5 passed) | PASS |
| `py_60_flatten_dict` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_61_parse_range_header` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (3 failed / 3 passed) | PASS |
| `py_62_sanitize_filename` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_63_rle_codec` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (5 failed / 1 passed) | PASS |
| `py_64_moving_avg` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (4 failed / 2 passed) | PASS |
| `py_65_binary_search_left` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (1 failed / 5 passed) | PASS |
| `py_66_parse_bool_env` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_67_canonical_query_str` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_68_redact_ipv4` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_69_validate_port` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_70_retry_jitter_bounds` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_71_unique_sorted_tags` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `py_72_diff_dict_keys` | `python` | PASS (6/6) | PASS (6/6) | CAUGHT (2 failed / 4 passed) | PASS |
| `ts_01_lww_sync_engine` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `ts_02_api_contract_guard` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (5 failed / 3 passed) | PASS |
| `ts_03_async_request_coalescer` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `ts_04_query_filter_compiler` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `ts_05_checkout_state_machine` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (2 failed / 6 passed) | PASS |
| `ts_06_pagination_cursor_codec` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `ts_07_multitenant_rbac_guard` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `ts_08_webhook_signature_verifier` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `ts_09_sliding_window_semaphore` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `ts_10_url_ssrf_guard` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |
| `ts_11_json_patch_rfc6902` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (7 failed / 1 passed) | PASS |
| `ts_12_event_bus_ordering` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (3 failed / 5 passed) | PASS |
| `ts_13_optimistic_concurrency_ledger` | `typescript` | PASS (8/8) | PASS (8/8) | CAUGHT (4 failed / 4 passed) | PASS |

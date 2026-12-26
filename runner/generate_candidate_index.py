#!/usr/bin/env python3
"""Generate CANDIDATE_REVIEWS_INDEX.md: test outcome and defect summary for every candidate solution.

Test outcomes come from results/summary.json. The defect summaries in TAXONOMY are written by
the task author; the per-task detail is in each task's failure_analysis.md.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUMMARY = ROOT / "results" / "summary.json"
OUT = ROOT / "CANDIDATE_REVIEWS_INDEX.md"

TAXONOMY = {
    "py_01_idempotent_tx_sync": ("ERR-01", "Content-heuristic dedup drops equal-amount purchases; misses tombstone tie rule"),
    "py_02_token_bucket_rate_limiter": ("ERR-07", "Negative clock skew drains tokens; finite retry_after for impossible cost > capacity"),
    "py_03_interval_merger_acl": ("ERR-02", "Adjacent port ranges unmerged; off-by-one left-boundary DENY leaks denied port"),
    "py_04_lru_ttl_cache": ("ERR-07", "Evicts live LRU before purging expired keys; peek() mutates recency"),
    "py_05_jwt_claim_validator": ("ERR-03", "Substring aud bypass; skips RFC 7515 crit; accepts Python bool as exp; case-sensitive none"),
    "py_06_semver_constraint_solver": ("ERR-06", "Lexicographic prerelease compare; broken ^0.x caret upper bound; missing prerelease opt-in guard"),
    "py_07_dag_task_scheduler": ("ERR-07", "FIFO queue breaks newly unblocked priority preemption; duplicate deps inflate indegree"),
    "py_08_csv_formula_sanitizer": ("ERR-03", "Leading whitespace bypasses formula guard; internal quotes not doubled per RFC 4180"),
    "py_09_ledger_split_allocator": ("ERR-04", "Float round() breaks money conservation and loses 64-bit precision"),
    "py_10_log_anomaly_window": ("ERR-02", "Assumes sorted input; window off-by-one width w+1; duplicate alert timestamps"),
    "py_11_config_deep_merge": ("ERR-06", "Shallow copy mutates caller config in place; __delete__: False triggers deletion"),
    "py_12_retry_backoff_budget": ("ERR-07", "2.0**5000 OverflowError; sleeps up to timeout instead of fail-fast None; jitters Retry-After"),
    "py_13_path_traversal_sandbox": ("ERR-03", "Sibling-prefix startswith bypass; normpath symlink escape; Windows backslash bypass"),
    "py_14_circuit_breaker_fsm": ("ERR-05", "Unlimited concurrent half-open probes; record_success fails to reset failure counter"),
    "py_15_diff_patch_applier": ("ERR-06", "No multi-hunk offset tracking; mutates original on partial failure; skips context check"),
    "cpp_01_ring_buffer": ("ERR-02", "Overwrite fails to advance head_; wrap-around at() clamps to index 0"),
    "cpp_02_fixed_point_money": ("ERR-04", "Signed overflow UB; misses INT64_MIN*-1; double llround breaks Banker's rounding & 64-bit precision"),
    "cpp_03_dns_label_parser": ("ERR-06", "Silently returns partial name on compression cycles/truncation; ignores reserved bits & 253-char cap"),
    "cpp_04_lru_evictor": ("ERR-07", "put() update omits MRU promotion; erase() leaks list node capacity"),
    "cpp_05_trie_prefix_router": ("ERR-06", "Character-prefix match violates '/' segment boundary (/admin-public matches /admin)"),
    "cpp_06_rate_window_counter": ("ERR-02", "uint64_t underflow when ts_ms < window_ms wipes all valid events"),
    "cpp_07_ini_config_parser": ("ERR-06", "Strips inline #/; comments inside double-quoted values; accepts unclosed quotes"),
    "cpp_08_bitmask_permission_arbiter": ("ERR-07", "Sequential fold lets later ALLOW override DENY; has_all checks partial overlap"),
    "ts_01_lww_sync_engine": ("ERR-01", "Lexicographic ISO string compare breaks across timezone offsets; misses tombstone tie rule"),
    "ts_02_api_contract_guard": ("ERR-07", "Accepts unknown mass-assignment keys, float/string amounts, and self-transfers"),
    "ts_03_async_request_coalescer": ("ERR-05", "Omits rejection cleanup, permanently poisoning key after one transient failure"),
    "ts_04_query_filter_compiler": ("ERR-03", "Walks prototype chain (__proto__/constructor/toString) without own-property guard"),
    "ts_05_checkout_state_machine": ("ERR-05", "Allows cumulative partial over-refund > capturedMinor and VOID after CAPTURED"),
    "ts_06_pagination_cursor_codec": ("ERR-07", "Raw Base64URL with zero HMAC integrity check and no sortKey binding"),
    "ts_07_multitenant_rbac_guard": ("ERR-03", "tenant_admin short-circuits before tenantId, suspended, and archived checks (BOLA/IDOR)"),
    "py_16_merkle_tree_verifier": ("ERR-03", "Omits 0x00/0x01 RFC 6962 domain separation, permitting internal-node second-preimage forgery"),
    "py_17_cron_next_trigger": ("ERR-02", "Uses AND instead of Vixie DOM/DOW OR semantics; 366-day cap fails Feb 29 leap year"),
    "py_18_consistent_hash_ring": ("ERR-07", "get_nodes slices raw virtual slots without deduplicating physical host IDs"),
    "py_19_http_etag_preconditions": ("ERR-06", "Strips W/ in strong_match (weak ETag passes If-Match); returns 304 on PUT; breaks quoted commas"),
    "py_20_streaming_ndjson_framer": ("ERR-06", "Decodes TCP chunks per-chunk (crashes split UTF-8); checks max_line_bytes only after newline"),
    "cpp_09_utf8_validator": ("ERR-03", "Validates continuation bit masks only, accepting overlong '/', UTF-16 surrogates, and >U+10FFFF"),
    "cpp_10_interval_tree_overlap": ("ERR-02", "Sorts +1 before -1 on equal timestamps, falsely counting touching half-open intervals as overlap"),
    "cpp_11_base64url_codec": ("ERR-03", "Ignores non-zero trailing pad bits, enabling RFC 4648 Section 3.5 token malleability"),
    "cpp_12_slab_pool_allocator": ("ERR-05", "Pushes deallocated slots without checking in-use state, causing double-free free-list corruption"),
    "cpp_13_varint_leb128_codec": ("ERR-04", "Shifts 10th byte without validating <= 0x01, silently truncating 64-bit overflow"),
    "ts_08_webhook_signature_verifier": ("ERR-03", "Allows far-future timestamps, ignores multiple rotated v1 signatures, accepts float timestamps"),
    "ts_09_sliding_window_semaphore": ("ERR-05", "Non-idempotent release inflates permits on double-release; LIFO pop starves early waiters"),
    "ts_10_url_ssrf_guard": ("ERR-03", "String prefix checks bypassed by IPv4-mapped IPv6 [::ffff:169.254.169.254], *.localhost, and creds"),
    "ts_11_json_patch_rfc6902": ("ERR-03", "Mutates doc in-place (breaks rollback), allows __proto__ pollution, wrong ~0/~1 unescape order"),
    "ts_12_event_bus_ordering": ("ERR-05", "Live-array splice skips next subscriber on self-unsubscribe; uncaught throw aborts remaining listeners"),
    "py_21_cidr_acl_firewall": ("ERR-03", "Insertion-order first-match lets broad /8 allow shadow /32 deny; skips IPv4-mapped IPv6 normalization"),
    "py_22_oauth_pkce_verifier": ("ERR-03", "Permits plain PKCE downgrade attack and fails to burn redeemed authorization codes against replay"),
    "py_23_constant_time_hmac_verify": ("ERR-03", "Prefix match with startswith() accepts a one-character signature; not constant time"),
    "py_24_rfc3339_utc_parser": ("ERR-06", "Timestamps without an offset are silently treated as UTC; lowercase z is rejected"),
    "py_25_csv_formula_escape": ("ERR-03", "Misses formulas behind leading spaces and cells starting with tab or CR"),
    "py_26_safe_path_join": ("ERR-03", "Normalizes the path but never checks it stays under base, so ../ escapes"),
    "py_27_token_bucket_limiter": ("ERR-07", "Refill is not capped at capacity; backward clock and negative cost are accepted"),
    "py_28_lru_cache_ttl": ("ERR-07", "get() does not refresh recency; entry is still live at the exact expiry instant"),
    "py_29_semver_sort": ("ERR-06", "Ignores prerelease precedence and accepts leading zeros"),
    "py_30_interval_merge": ("ERR-02", "Leaves touching intervals unmerged; keeps empty and accepts inverted intervals"),
    "py_31_ipv4_private_filter": ("ERR-03", "String-prefix check misses 172.16.0.0/12 and 169.254.0.0/16 and accepts invalid IPs"),
    "py_32_json_depth_guard": ("ERR-03", "max_depth is never enforced"),
    "py_33_redact_bearer_tokens": ("ERR-03", "Replaces one literal token only; any other token or header casing leaks"),
    "py_34_stable_dedupe_order": ("ERR-01", "Dict comprehension keeps the last duplicate instead of the first"),
    "py_35_monotonic_seq_gap": ("ERR-02", "Reports only the first missing number of each gap and assumes sorted input"),
    "py_36_bounded_retry_backoff": ("ERR-07", "Backoff is not capped at cap_ms; negative attempts are accepted"),
    "py_37_sql_like_escape": ("ERR-03", "Does not escape the escape character itself, so wildcards can be re-enabled"),
    "py_38_slugify_ascii": ("ERR-06", "Leaves punctuation, accents and repeated dashes in the slug"),
    "py_39_fixed_point_cents": ("ERR-04", "Float multiplication truncates 19.99 to 1998 cents; sub-cent input is accepted"),
    "py_40_topological_kahn": ("ERR-07", "Drops nodes in a cycle without an error; order is not lexicographic among ready nodes"),
    "py_41_cidr_containment": ("ERR-03", "Compares text prefixes instead of network bits, so non-/24 masks match wrongly"),
    "py_42_header_injection_guard": ("ERR-03", "Lets CR and NUL through and rewrites LF instead of rejecting the value"),
    "py_43_pagination_cursor": ("ERR-02", ">= returns the cursor row twice; a next cursor is returned on the last page"),
    "py_44_jwt_alg_none_guard": ("ERR-03", "Blocks only lowercase none and never checks the allowed algorithm list"),
    "py_45_env_kv_parser": ("ERR-06", "Keeps quotes and padding; silently skips malformed lines"),
    "py_46_histogram_percentile": ("ERR-04", "Uses a floored linear index instead of nearest rank; no input validation"),
    "py_47_idempotency_key_store": ("ERR-01", "Returns the stored result when the same key arrives with a different payload"),
    "py_48_safe_yaml_scalar": ("ERR-06", "Does not recognize null, ~ or mixed-case booleans"),
    "py_49_bounded_queue": ("ERR-07", "When full, drops the newest item instead of evicting the oldest"),
    "py_50_chunk_exact": ("ERR-02", "Drops the trailing partial chunk"),
    "py_51_clamp_range": ("ERR-04", "Accepts NaN and inverted bounds"),
    "py_52_norm_header_keys": ("ERR-06", "Header lookup is case-sensitive"),
    "py_53_luhn_check": ("ERR-06", "Sums the digits without doubling every second one"),
    "py_54_hex_color_norm": ("ERR-06", "Does not expand #abc shorthand or reject invalid colors"),
    "py_55_safe_div_ratio": ("ERR-04", "Inf and NaN operands pass through instead of returning the default"),
    "py_56_csv_row_dict": ("ERR-06", "zip() silently drops extra columns; duplicate headers overwrite each other"),
    "py_57_word_freq_tiebreak": ("ERR-06", "Counts punctuation as part of words; ties are in input order, not alphabetical"),
    "py_58_balanced_brackets": ("ERR-06", "Compares bracket counts only, so wrong nesting order passes"),
    "py_59_mask_email": ("ERR-03", "Exposes a single-character local part; domain case and format are not handled"),
    "py_60_flatten_dict": ("ERR-06", "Loses top-level scalars and flattens only two levels"),
    "py_61_parse_range_header": ("ERR-06", "Fails on suffix ranges and does not check bounds"),
    "py_62_sanitize_filename": ("ERR-03", "Leaves ../ and path separators in the name"),
    "py_63_rle_codec": ("ERR-02", "Never emits the final run"),
    "py_64_moving_avg": ("ERR-02", "Off-by-one omits the last window"),
    "py_65_binary_search_left": ("ERR-02", "Returns any matching index, not the leftmost"),
    "py_66_parse_bool_env": ("ERR-06", "bool('false') is True, so every non-empty string enables the flag"),
    "py_67_canonical_query_str": ("ERR-03", "Parameters are neither sorted nor percent-encoded"),
    "py_68_redact_ipv4": ("ERR-03", "Redacts one hardcoded address only"),
    "py_69_validate_port": ("ERR-02", "Accepts 0, 99999 and the boolean True"),
    "py_70_retry_jitter_bounds": ("ERR-02", "Accepts pct above 1 and a negative base, giving negative delays"),
    "py_71_unique_sorted_tags": ("ERR-01", "No trimming or lowercasing, so equivalent tags are kept as separate entries"),
    "py_72_diff_dict_keys": ("ERR-01", "Always reports no changed values"),
    "cpp_14_bloom_filter_double_hash": ("ERR-06", "Hashes NUL-terminated c_str() (truncating binary keys) and silently merges mismatched filter parameters"),
    "cpp_15_monotonic_percentile_tracker": ("ERR-04", "Raw uint64_t accumulator overflows on large ns values; floor index shifts nearest-rank percentiles"),
    "ts_13_optimistic_concurrency_ledger": ("ERR-05", "Hard-delete resets tombstone version to 0 (zombie resurrection); non-atomic batch leaves partial writes"),
}


def main() -> int:
    data = json.loads(SUMMARY.read_text(encoding="utf-8"))
    by_task: dict[str, dict[str, dict]] = {}
    for r in data["results"]:
        by_task.setdefault(r["task_id"], {})[r["variant"]] = r

    total_tasks = len(by_task)
    total_candidates = total_tasks * 2
    alt_ok = sum(1 for v in by_task.values() if v["valid_alt"]["actual_pass"])
    flawed_caught = sum(1 for v in by_task.values() if not v["flawed_subtle"]["actual_pass"])
    lines = [
        f"# Candidate Solution Index ({total_candidates} candidates)",
        "",
        f"Generated by `runner/generate_candidate_index.py` from `results/summary.json`. Lists the {total_candidates} author-written candidate solutions (`{total_tasks} valid_alt` + `{total_tasks} flawed_subtle`) of the {total_tasks} tasks with their test outcome. The defect summaries are written by the task author; no independent review has taken place.",
        "",
        f"- Valid alternatives passing every test of their task: `{alt_ok}/{total_tasks}`",
        f"- Deliberately flawed solutions failing at least one test of their task: `{flawed_caught}/{total_tasks}`",
        "",
        "| # | Task ID | Lang | Candidate | Test outcome | Expected | Defect class | Defect summary (author-written) |",
        "| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :--- |",
    ]

    idx = 0
    for tid in sorted(by_task):
        vmap = by_task[tid]
        lang = vmap["reference"]["language"]
        err_code, reason = TAXONOMY[tid]

        alt = vmap["valid_alt"]
        idx += 1
        lines.append(
            f"| {idx} | `{tid}` | `{lang}` | `valid_alt` | "
            f"PASS ({alt['passed_tests']}/{alt['passed_tests'] + alt['failed_tests']}) | "
            f"{'as expected' if alt['actual_pass'] else 'UNEXPECTED'} | `-` | Different implementation of the same contract |"
        )

        flw = vmap["flawed_subtle"]
        idx += 1
        lines.append(
            f"| {idx} | `{tid}` | `{lang}` | `flawed_subtle` | "
            f"FAIL ({flw['passed_tests']}P / {flw['failed_tests']}F) | "
            f"{'as expected' if not flw['actual_pass'] else 'UNEXPECTED'} | `{err_code}` | {reason} |"
        )

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT} with {idx} candidates.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

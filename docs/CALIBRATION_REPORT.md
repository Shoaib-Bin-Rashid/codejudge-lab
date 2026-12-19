# Evaluation Calibration & Bias Audit Report

> **Provenance Notice (Synthetic Fixture):** Section 1 and Section 2 below are computed on `data/calibration_annotations.jsonl`, a **synthetic multi-rater demonstration fixture** authored to unit-test the statistical formulas (`Cohen's kappa`, `QWK`, `Krippendorff's alpha`, and pairwise position-bias detection). They are **NOT** independent human-reviewer agreement measurements (`independent_human_ratings = 0`). Section 3 is computed directly from actual benchmark execution output (`results/summary.json`).

Generated deterministically by `runner/calibration.py` from `data/calibration_annotations.jsonl` (synthetic fixture) and `results/summary.json` (executed benchmark runs).

## 1. Inter-Rater Agreement Engine Check (Synthetic 3-Rater Fixture — NOT Human Panel)

| Metric | Value | Calibration Target | Status |
| :--- | :---: | :---: | :---: |
| Annotated Tasks | `20` | >= 20 | PASS |
| Cohen's Kappa (Pass/Fail Verdict) | `0.8936` | >= 0.80 | PASS |
| Quadratic Weighted Kappa (0-100 Rubric) | `0.9958` | >= 0.85 | PASS |
| Krippendorff's Alpha (3-Rater Ordinal) | `0.9969` | >= 0.80 | PASS |

## 2. Pairwise Swap Position-Bias Audit

- **Total A/B Swap Pairs:** `20`
- **Consistent Under Swap:** `19/20` (`95.0%`)
- **Order-Flipped Judgments:** `1`
- **Position-A Win Share:** `50.0%` (ideal unbiased = `50.0%`)
- **Bias Alert Triggered:** `False`

## 3. Pass-Rate Blindness Analysis (`flawed_subtle` vs Naive Test Pass Ratio)

Demonstrates why evaluating AI-generated code solely by aggregate test pass percentage fails: subtle defects frequently pass >50% of unit tests while violating a critical correctness or security invariant.

- **Flawed Candidates Audited:** `50`
- **Flawed Candidates Passing >= 50% of Tests:** `48/50` (`96.0%`)
- **Mean Flawed Candidate Test Pass Ratio:** `60.8%`
- **Highest Flawed Candidate Test Pass Ratio:** `81.8%`

### Top Deceptive Subtle Failures (High Test Pass Rate, Still Caught by Invariant Tests)

| Task ID | Language | Tests Passed by Flawed Candidate | Naive Pass Ratio |
| :--- | :---: | :---: | :---: |
| `cpp_15_monotonic_percentile_tracker` | `cpp` | `9/11` | `81.8%` |
| `cpp_11_base64url_codec` | `cpp` | `7/9` | `77.8%` |
| `cpp_14_bloom_filter_double_hash` | `cpp` | `7/9` | `77.8%` |
| `py_01_idempotent_tx_sync` | `python` | `7/9` | `77.8%` |
| `cpp_10_interval_tree_overlap` | `cpp` | `6/8` | `75.0%` |
| `cpp_13_varint_leb128_codec` | `cpp` | `6/8` | `75.0%` |
| `py_02_token_bucket_rate_limiter` | `python` | `6/8` | `75.0%` |
| `py_04_lru_ttl_cache` | `python` | `6/8` | `75.0%` |
| `py_16_merkle_tree_verifier` | `python` | `6/8` | `75.0%` |
| `py_17_cron_next_trigger` | `python` | `6/8` | `75.0%` |

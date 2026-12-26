# Changelog — `codejudge-lab`

## [Unreleased]

### Changed
- README, reports, dashboard and candidate index now cover all `100` core tasks (`72` Python, `15` C++17, `13` TypeScript; `300/300` runs, `712` tests). They still described the earlier 50-task set.
- `runner/generate_candidate_index.py` no longer fails on `py_23`–`py_72`; each has an error code and root cause.

## [1.1.0] — 2026-12-18

### Added
- **Expanded to 50 Original Tasks / 100 Candidate Solutions / 412 Reference Tests (`150/150` discriminative runs verified):**
  - Python (`22` tasks, `177` tests): `py_21_cidr_acl_firewall`, `py_22_oauth_pkce_verifier`
  - C++17 (`15` tasks, `131` tests): `cpp_14_bloom_filter_double_hash`, `cpp_15_monotonic_percentile_tracker`
  - TypeScript (`13` tasks, `104` tests): `ts_13_optimistic_concurrency_ledger`
- **Inter-Rater Agreement & Bias Calibration Engine (`runner/calibration.py` + `tests/test_calibration.py` + `docs/CALIBRATION_REPORT.md`):** Zero-dependency statistical auditor computing Cohen's Kappa (`0.8936`), Quadratic Weighted Kappa (`0.9958`), Krippendorff's Alpha (`0.9969`), pairwise A/B swap position-bias consistency (`95.0%`), and Pass-Rate Blindness diagnostics (`48/50 = 96.0%` of subtly flawed candidates pass `>= 50%` of naive tests yet are caught 100% by discriminative invariants).
- Fixed `tasks/python/_loader.py` to register dynamically loaded modules in `sys.modules` prior to `exec_module()`, enabling `@dataclass` with `from __future__ import annotations` across Python 3.10–3.13.
- Updated GitHub Actions CI to execute all `150` runs, `runner/calibration.py`, and all `20` meta-tests (`tests/test_runner.py` + `tests/test_calibration.py`).

## [1.0.0] — 2026-12-18

## CodeJudge-Lab v1.0.0

Initial stable release of the multi-language AI code evaluation benchmark across **Python (20)**, **C++17 (13)**, and **TypeScript (12)**.

### Verified Highlights
- **45 original software engineering tasks** covering sync consistency, concurrency, systems boundaries, cryptography/protocols, and application security
- **368 automated tests + 6 harness integrity meta-tests**
- **90 evaluated candidate implementations** (`45 valid_alt` + `45 flawed_subtle`) — **`135/135` discriminative invariants verified**
- Full structured tabular rubrics (`rubric.md`), multi-section failure analyses (`failure_analysis.md`), `CANDIDATE_REVIEWS_INDEX.md`, interactive `docs/benchmark-matrix.html`, `Dockerfile`, and green GitHub Actions CI.

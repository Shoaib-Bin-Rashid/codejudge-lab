# CodeJudge-Lab — Reproducible Multi-Language AI Code Evaluation Benchmark

[![CI](https://github.com/Shoaib-Bin-Rashid/codejudge-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/Shoaib-Bin-Rashid/codejudge-lab/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**CodeJudge-Lab** is an independent, reproducible software engineering evaluation benchmark spanning **Python**, **C++17**, and **TypeScript**. It is built around a central evaluation engineering thesis:

> **Passing happy-path unit tests is necessary, not sufficient.** Realistic AI-generated code often looks idiomatic and passes basic assertions while harboring subtle correctness, concurrency, boundary, security, or data-integrity defects.

Every task in CodeJudge-Lab pairs a realistic software engineering problem with:
- A complete **problem specification** (`problem.md`) with explicit constraints and edge-case contracts
- A verified **reference implementation** (`reference.*`)
- A comprehensive **automated test suite** covering both happy paths and subtle edge cases
- **Two candidate implementations** per task (`valid_alt.*` and `flawed_subtle.*`) — 200 evaluated candidate solutions total
- A structured **grading rubric** (`rubric.md`) with objective point allocation and fail-closed criteria
- A **failure analysis** (`failure_analysis.md`): a full write-up of why the flawed candidate fails for the first 50 tasks; for `py_23`–`py_72` the root cause is one line in [CANDIDATE_REVIEWS_INDEX.md](CANDIDATE_REVIEWS_INDEX.md)
- An executable **evaluation calibration & bias auditor** (`runner/calibration.py`) implementing Cohen's Kappa, Quadratic Weighted Kappa, Krippendorff's Alpha, and pairwise swap position-bias checks (unit-tested on analytical cases and synthetic calibration fixtures — `0` independent human ratings published), plus actual **Pass-Rate Blindness** measurement across executed benchmark runs (`95/100 = 95.0%` of synthetic `flawed_subtle` candidates pass `>= 50%` of task unit tests yet fail discriminative invariants)

---

## Benchmark Composition

| Language | Tasks | Reference Sols | Candidate Sols | Automated Tests | Toolchain |
| :--- | ---: | ---: | ---: | ---: | :--- |
| **Python 3** | 72 | 72 | 144 (72 valid alt + 72 flawed) | 477 (`pytest`) | Python 3.10+, `pytest` |
| **C++17** | 15 | 15 | 30 (15 valid alt + 15 flawed) | 131 (`clang++` / `g++`) | C++17 (`-O2 -Wall -Wextra`) |
| **TypeScript** | 13 | 13 | 26 (13 valid alt + 13 flawed) | 104 (`vitest`) | Node 20+, `tsc --strict`, `vitest` |
| **Total** | **100** | **100** | **200** | **712** (+25 harness & calibration tests) | **300 Verified Runs** |

A separate suite of **30 multi-file repository regression tasks** lives in `tasks/repo_regression/` (`360` control runs, `0/60` false passes, `0/60` false rejections; see `results/repo_regression_30_3x.json`). It is not counted in the table above.

---

## Repository Layout

```text
codejudge-lab/
├── runner/
│   ├── evaluate.py              # Deterministic multi-language benchmark harness
│   ├── calibration.py           # Inter-rater kappa/alpha, position-bias & pass-rate blindness auditor
│   ├── generate_candidate_index.py
│   └── generate_dashboard.py    # Interactive standalone HTML benchmark matrix builder
├── tasks/
│   ├── python/                  # 72 original Python engineering tasks
│   │   └── py_01_idempotent_tx_sync/
│   │       ├── problem.md
│   │       ├── reference.py
│   │       ├── candidates/
│   │       │   ├── valid_alt.py
│   │       │   └── flawed_subtle.py
│   │       ├── tests/test_task.py
│   │       ├── rubric.md
│   │       └── failure_analysis.md
│   ├── cpp/                     # 15 original C++17 systems & algorithmic tasks
│   ├── typescript/              # 13 original strict TypeScript tasks
│   └── repo_regression/         # 30 multi-file repository regression tasks (separate suite)
├── data/
│   └── calibration_annotations.jsonl  # 3-rater + A/B swap calibration dataset
├── docs/
│   ├── CALIBRATION_REPORT.md    # Auto-generated inter-rater & bias calibration report
│   ├── benchmark-matrix.html    # Standalone interactive dark-mode benchmark dashboard
│   ├── ERROR_TAXONOMY.md        # Failure classification taxonomy across flawed candidates
│   └── PEER_REVIEW_PROTOCOL.md  # Rubric calibration & inter-rater review workflow
├── tests/
│   ├── test_runner.py           # Harness & artifact completeness meta-tests
│   └── test_calibration.py      # Statistical agreement & bias-detection unit tests
├── results/
│   └── summary.json             # Machine-readable verified benchmark output
├── BENCHMARK_REPORT.md          # Auto-generated human-readable verification report
├── CANDIDATE_REVIEWS_INDEX.md   # Complete audit ledger of all 200 candidate reviews
├── Dockerfile                   # Reproducible multi-language execution container
└── .github/workflows/ci.yml     # Automated CI verification across all 300 runs + calibration
```

---

## Quick Start (Reproducible Execution)

### Option 1: Local Multi-Language Run
```bash
# 1. Install TypeScript runner dependencies
npm ci

# 2. Run all 100 tasks x 3 implementations (300 deterministic runs)
python3 runner/evaluate.py --all --output results/summary.json --report BENCHMARK_REPORT.md

# 3. Run inter-rater agreement, position-bias & pass-rate blindness calibration
python3 runner/calibration.py
pytest tests/ -v
```

### Option 2: Filter by Language or Single Task
```bash
python3 runner/evaluate.py --lang python
python3 runner/evaluate.py --lang cpp
python3 runner/evaluate.py --lang typescript
python3 runner/evaluate.py --task py_01_idempotent_tx_sync
```

### Option 3: Docker Container (Fully Isolated)
```bash
docker build -t codejudge-lab .
docker run --rm codejudge-lab
```

---

## Expected Verification Invariant

Every run of `runner/evaluate.py` enforces a strict **discriminative validity check** on all 100 tasks:
1. **`reference` MUST PASS 100%** of automated tests.
2. **`valid_alt` MUST PASS 100%** of automated tests (proving tests check behavior, not brittle implementation details).
3. **`flawed_subtle` MUST FAIL** at least one targeted edge-case test (proving the suite catches real AI-style subtle defects).

If any task violates any of these three invariants, `runner/evaluate.py` exits with a non-zero exit code.

---

## Documentation
- [BENCHMARK_REPORT.md](BENCHMARK_REPORT.md) — Verified execution matrix across all 100 tasks and 300 runs
- [CANDIDATE_REVIEWS_INDEX.md](CANDIDATE_REVIEWS_INDEX.md) — Complete audit ledger of all 200 candidate reviews (100 approved alternatives + 100 rejected subtle failures)
- [docs/CALIBRATION_REPORT.md](docs/CALIBRATION_REPORT.md) — Inter-rater agreement (`Cohen's kappa`, `QWK`, `Krippendorff's alpha`), pairwise swap position-bias audit, and pass-rate blindness diagnostics
- [docs/benchmark-matrix.html](docs/benchmark-matrix.html) — Standalone interactive dark-mode benchmark dashboard
- [docs/ERROR_TAXONOMY.md](docs/ERROR_TAXONOMY.md) — Taxonomy of subtle failure modes tested across Python, C++17, and TypeScript
- [docs/PEER_REVIEW_PROTOCOL.md](docs/PEER_REVIEW_PROTOCOL.md) — Task authoring, rubric calibration, and inter-rater agreement checklist

---

## License
MIT License — see [LICENSE](LICENSE).

# CodeJudge-Lab — Reproducible Multi-Language AI Code Evaluation Benchmark

[![CI](https://github.com/Shoaib-Bin-Rashid/codejudge-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/Shoaib-Bin-Rashid/codejudge-lab/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**CodeJudge-Lab** is an independent, reproducible software engineering evaluation benchmark spanning **Python**, **C++17**, and **TypeScript**. It is built around a central evaluation engineering thesis:

> **Passing happy-path unit tests is necessary, not sufficient.** Realistic AI-generated code often looks idiomatic and passes basic assertions while harboring subtle correctness, concurrency, boundary, security, or data-integrity defects.

Every task in CodeJudge-Lab pairs a realistic software engineering problem with:
- A complete **problem specification** (`problem.md`) with explicit constraints and edge-case contracts
- A verified **reference implementation** (`reference.*`)
- A comprehensive **automated test suite** covering both happy paths and subtle edge cases
- **Two candidate implementations** per task (`valid_alt.*` and `flawed_subtle.*`) — 90 evaluated candidate solutions total
- A structured **grading rubric** (`rubric.md`) with objective point allocation and fail-closed criteria
- A written **failure analysis** (`failure_analysis.md`) explaining *why* the flawed candidate fails, how naive tests miss it, and how the benchmark suite catches it deterministically

---

## Benchmark Composition

| Language | Tasks | Reference Sols | Candidate Sols | Automated Tests | Toolchain |
| :--- | ---: | ---: | ---: | ---: | :--- |
| **Python 3** | 20 | 20 | 40 (20 valid alt + 20 flawed) | 161 (`pytest`) | Python 3.10+, `pytest` |
| **C++17** | 13 | 13 | 26 (13 valid alt + 13 flawed) | 111 (`clang++` / `g++`) | C++17 (`-O2 -Wall -Wextra`) |
| **TypeScript** | 12 | 12 | 24 (12 valid alt + 12 flawed) | 96 (`vitest`) | Node 20+, `tsc --strict`, `vitest` |
| **Total** | **45** | **45** | **90** | **368** (+6 harness tests) | **135 Verified Runs** |

---

## Repository Layout

```text
codejudge-lab/
├── runner/
│   └── evaluate.py              # Deterministic multi-language benchmark harness
├── tasks/
│   ├── python/                  # 15 original Python engineering tasks
│   │   └── py_01_idempotent_tx_sync/
│   │       ├── problem.md
│   │       ├── reference.py
│   │       ├── candidates/
│   │       │   ├── valid_alt.py
│   │       │   └── flawed_subtle.py
│   │       ├── tests/test_task.py
│   │       ├── rubric.md
│   │       └── failure_analysis.md
│   ├── cpp/                     # 8 original C++17 systems & algorithmic tasks
│   └── typescript/              # 7 original strict TypeScript tasks
├── docs/
│   ├── ERROR_TAXONOMY.md        # Failure classification across all 30 flawed candidates
│   └── PEER_REVIEW_PROTOCOL.md  # Rubric calibration & inter-rater review workflow
├── results/
│   └── summary.json             # Machine-readable verified benchmark output
├── BENCHMARK_REPORT.md          # Auto-generated human-readable verification report
├── Dockerfile                   # Reproducible multi-language execution container
└── .github/workflows/ci.yml     # Automated CI verification across all 90 runs
```

---

## Quick Start (Reproducible Execution)

### Option 1: Local Multi-Language Run
```bash
# 1. Install TypeScript runner dependencies
npm ci

# 2. Run all 45 tasks x 3 implementations (135 deterministic runs)
python3 runner/evaluate.py --all --output results/summary.json --report BENCHMARK_REPORT.md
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

Every run of `runner/evaluate.py` enforces a strict **discriminative validity check** on all 45 tasks:
1. **`reference` MUST PASS 100%** of automated tests.
2. **`valid_alt` MUST PASS 100%** of automated tests (proving tests check behavior, not brittle implementation details).
3. **`flawed_subtle` MUST FAIL** at least one targeted edge-case test (proving the suite catches real AI-style subtle defects).

If any task violates any of these three invariants, `runner/evaluate.py` exits with a non-zero exit code.

---

## Documentation
- [BENCHMARK_REPORT.md](BENCHMARK_REPORT.md) — Verified execution matrix across all 45 tasks and 135 runs
- [CANDIDATE_REVIEWS_INDEX.md](CANDIDATE_REVIEWS_INDEX.md) — Complete audit ledger of all 90 candidate reviews (45 approved alternatives + 45 rejected subtle failures)
- [docs/benchmark-matrix.html](docs/benchmark-matrix.html) — Standalone interactive dark-mode benchmark dashboard
- [docs/ERROR_TAXONOMY.md](docs/ERROR_TAXONOMY.md) — Taxonomy of subtle failure modes tested across Python, C++17, and TypeScript
- [docs/PEER_REVIEW_PROTOCOL.md](docs/PEER_REVIEW_PROTOCOL.md) — Task authoring, rubric calibration, and inter-rater agreement checklist

---

## License
MIT License — see [LICENSE](LICENSE).

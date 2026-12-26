# Methodology

This document explains how each number in the README is produced. Everything here concerns control runs of author-written material. There is no model evaluation result and no human review in this repository.

## 1. Core tasks (100)

72 Python, 15 C++17 and 13 TypeScript tasks. For each task `runner/evaluate.py` runs the task's test suite three times, once per solution:

| Solution | Expected | What the check shows |
| :--- | :--- | :--- |
| `reference.*` | passes every test | the tests can be satisfied |
| `candidates/valid_alt.*` | passes every test | the tests accept a second, differently written correct solution |
| `candidates/flawed_subtle.*` | fails at least one test | at least one test detects the planted defect |

- Python suites run with `pytest`, TypeScript suites with `vitest`, C++ suites are compiled with `-std=c++17 -O2 -Wall -Wextra` and report one result per `CHECK` assertion.
- 100 tasks x 3 solutions = 300 runs. The runner exits non-zero unless all 300 have the expected outcome.
- "713 test cases" is the sum of tests passed by the reference solutions: 478 pytest functions, 104 vitest tests and 131 C++ `CHECK` assertions.
- `results/summary.json` stores, per run, the pass/fail outcome, the counts and the names of the failed tests. A unit test checks that each task's `failure_analysis.md` lists exactly the tests its flawed solution fails.
- CI regenerates the results and compares them with the committed file (`runner/compare_results.py`). For the flawed C++ solutions only pass/fail is compared, because some of them rely on undefined behaviour and the set of failing checks can depend on the compiler.

## 2. Bug-fix fixtures (30)

Each fixture under `tasks/repo_regression/` contains:

- solver-visible: `problem.md`, `acceptance_criteria.md`, `baseline/` (a small Python package with a defect);
- evaluator-only: `eval_tests/test_regression.py` (targets the defect), `eval_tests/test_unrelated.py`, and `solutions/` with `reference.patch`, `valid_alt.patch`, `plausible_wrong.patch`, `rubric.md`, `metadata.json`.

`runner/evaluate_repo_regression.py --repeats 3` copies the baseline into a fresh temporary directory for every run, applies one variant and runs both test files:

| Variant | Kind | Expected regression test result |
| :--- | :--- | :--- |
| unpatched baseline | negative control | fails |
| `plausible_wrong.patch` | negative control | fails |
| `reference.patch` | valid patch | passes |
| `valid_alt.patch` | valid patch | passes |

- 30 fixtures x 4 variants x 3 repeats = 360 runs, stored in `results/repo_regression_30_3x.json`.
- "0 of 60 valid patches rejected" and "0 of 60 negative controls accepted" count fixture-variant pairs (30 x 2 each). The field `variant_breakdown_all_repeats` gives the same information per run: 90/90 passes for each valid patch, 0/90 for each negative control.
- The unrelated test must pass for the baseline and both valid patches (0 failures recorded).
- The runner exits non-zero on any valid patch rejected, any negative control accepted, any runner error, or any disagreement between repeats.

### Fixture provenance (from `solutions/metadata.json`, self-declared)

| Provenance value | Count | Fixtures |
| :--- | ---: | :--- |
| `original_synthetic_repo_regression` | 15 | `reg_16`-`reg_30` |
| `reconstructed_from_owned_repo` | 7 | `reg_03`, `reg_04`, `reg_05`, `reg_07`, `reg_08`, `reg_09`, `reg_10` |
| `authentic_external_historical_bug` | 5 | `reg_11`-`reg_15` |
| `actual_bug_fix` | 3 | `reg_01`, `reg_02`, `reg_06` |

In every case the fixture code is a small reproduction written by the author. The link between a fixture and the upstream commit named in its metadata has not been independently verified.

## 3. Leak check

`runner/leak_check.py` scans the files a solver or reviewer would see (core `problem.md` and `candidates/*`; fixture `problem.md`, `acceptance_criteria.md` and `baseline/`) and fails if a comment or docstring labels a defect (`# BUG`, `FIXME`, "subtly flawed", ...) or if a statement refers to the answer files. Both runners call it before running anything, and `tests/test_runner.py` tests the check itself.

## 4. What is not measured

- Model performance. See `docs/MODEL_EVALUATION_STATUS.md` for why the recorded exploratory runs are not a result.
- Agreement between reviewers. No reviewer other than the author exists; `docs/CALIBRATION_REPORT.md` uses synthetic ratings to exercise the formulas only.
- Correctness of a patch beyond the fixture's own tests.

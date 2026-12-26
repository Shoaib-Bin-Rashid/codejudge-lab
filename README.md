# CodeJudge-Lab

[![CI](https://github.com/Shoaib-Bin-Rashid/codejudge-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/Shoaib-Bin-Rashid/codejudge-lab/actions/workflows/ci.yml)

A code-evaluation harness with its own control data. Every task ships three author-written solutions, and the harness checks that the task's tests accept the two correct ones and reject the deliberately flawed one. All tasks, solutions and fixtures are synthetic and written by the author. No model solve rate is claimed and no human review has taken place (see [Limits](#limits)).

## What is in the repository

**100 coding tasks** (72 Python, 15 C++17, 13 TypeScript) under `tasks/python`, `tasks/cpp` and `tasks/typescript`. Each task has:

- `problem.md`: the statement (signatures, input domain, edge cases, examples)
- `reference.*`: a reference solution
- `candidates/valid_alt.*`: a second correct solution, written differently
- `candidates/flawed_subtle.*`: a deliberately flawed solution
- a test suite, `rubric.md`, and `failure_analysis.md` (the defect, an input that exposes it, and the tests that fail)

**30 small multi-file bug-fix fixtures** under `tasks/repo_regression`. Each has a `baseline/` package that contains a defect, a statement, a focused regression test, an unrelated test, and three patches: `reference.patch`, `valid_alt.patch` and `plausible_wrong.patch` (a patch that looks reasonable but does not fix the defect). Fixture code is author-written; `solutions/metadata.json` records for each fixture whether it is modelled on a bug from another repository (self-declared, not independently verified).

## Results (control runs only)

| Check | Result | Committed evidence |
| :--- | :--- | :--- |
| Core tasks: reference passes all tests | 100 / 100 | [`results/summary.json`](results/summary.json) |
| Core tasks: valid alternative passes all tests | 100 / 100 | same |
| Core tasks: flawed solution fails at least one test | 100 / 100 | same |
| Core test cases (sum over reference suites) | 713 = 478 pytest functions + 104 vitest tests + 131 C++ `CHECK` assertions | same, and [`BENCHMARK_REPORT.md`](BENCHMARK_REPORT.md) |
| Fixture control runs | 360 = 30 fixtures x 4 variants x 3 repeats | [`results/repo_regression_30_3x.json`](results/repo_regression_30_3x.json) |
| Fixtures: valid patches rejected | 0 of 60 (reference patch passes in 90/90 runs, valid alternative in 90/90) | same |
| Fixtures: negative controls accepted | 0 of 60 (plausible-but-wrong patch passes in 0/90 runs, unpatched baseline in 0/90) | same |

"0 of 60" counts fixture-variant pairs (30 fixtures x 2 valid patches, and 30 fixtures x 2 negative controls); the "/90" figures count every repeat. Both come from the same 360 runs.

These numbers show that the tests separate the author's own correct and incorrect solutions. They say nothing about how any model performs.

## Reproduce

Requirements: Python 3.12 with `pytest`, Node 22, a C++17 compiler (`g++` or `clang++`) and `git`. These are the versions CI uses.

```bash
pip install -r requirements.txt && npm ci

# 100 tasks x 3 solutions = 300 runs; rewrites results/summary.json and BENCHMARK_REPORT.md
python3 runner/evaluate.py --all --output results/summary.json --report BENCHMARK_REPORT.md

# 30 fixtures x 4 variants x 3 repeats = 360 runs; rewrites results/repo_regression_30_3x.json
python3 runner/evaluate_repo_regression.py --repeats 3

# leak check: no solver-visible file may label its defect or point at the answer files
python3 runner/leak_check.py

# harness unit tests; they also check that every failure_analysis.md lists exactly the tests that fail
pytest tests -q
```

Both runners exit non-zero if any outcome differs from the expected one. A single task or language: `python3 runner/evaluate.py --task py_01_idempotent_tx_sync` or `--lang cpp`.

CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) runs all four commands on every push and pull request, compares the regenerated core results with the committed `results/summary.json` (`runner/compare_results.py`), and fails if any valid patch is rejected or any negative control is accepted.

## Layout

```text
runner/evaluate.py                  core task runner (300 runs)
runner/evaluate_repo_regression.py  fixture control runner (360 runs)
runner/leak_check.py                defect-label and answer-reference check
runner/compare_results.py           committed vs regenerated core results
runner/calibration.py               agreement statistics and flawed-solution pass ratios
runner/evaluate_models.py           harness used for the exploratory model runs
runner/generate_*.py                generators for the candidate index and the HTML matrix
tasks/                              100 tasks and 30 fixtures
results/                            committed outputs of the runs above, plus raw exploratory model outputs
tests/                              harness unit tests
docs/                               methodology, defect categories, exploratory model runs
```

## Other documents

- [`docs/BENCHMARK_METHODOLOGY_AND_EVAL_REPORT.md`](docs/BENCHMARK_METHODOLOGY_AND_EVAL_REPORT.md): how each number is computed, and fixture provenance.
- [`CANDIDATE_REVIEWS_INDEX.md`](CANDIDATE_REVIEWS_INDEX.md): generated list of the 200 candidate solutions with their test outcome and the author's one-line defect summary.
- [`docs/ERROR_TAXONOMY.md`](docs/ERROR_TAXONOMY.md): the defect categories used for the flawed solutions.
- [`docs/CALIBRATION_REPORT.md`](docs/CALIBRATION_REPORT.md): output of `runner/calibration.py`. Its agreement statistics are computed on a synthetic file of made-up ratings to exercise the formulas; they are not measurements of reviewers.
- [`docs/MODEL_EVALUATION_STATUS.md`](docs/MODEL_EVALUATION_STATUS.md): exploratory runs of small open-weight models on the fixtures. Not a controlled comparison; no solve rate is claimed.
- [`docs/benchmark-matrix.html`](docs/benchmark-matrix.html): generated HTML table of the core results.

## Limits

- **Author-written controls.** The reference, the alternative, the flawed solution and the tests of each task come from the same author. The control runs show internal consistency; they do not show that the tests would catch defects the author did not think of.
- **Synthetic tasks.** Tasks are short single-file exercises. 50 of the 72 Python tasks (`py_23` to `py_72`) are one function or one small class with 6 or 7 tests. They are not drawn from production code.
- **No model solve rate.** The exploratory model runs in `docs/MODEL_EVALUATION_STATUS.md` used arms that differ in temperature, repeats and prompt format, and were recorded while 20 of the 30 fixture baselines still carried a comment naming the defect. They are kept as raw data only.
- **No human review yet.** Nobody other than the author has reviewed the statements, solutions or rubrics. `docs/PEER_REVIEW_PROTOCOL.md` is an unused template.
- **Small fixtures.** Each fixture is a package of a few files with one or two regression tests and one unrelated test (73 test functions across the 30 fixtures). A patch that passes them is not proven correct in general.
- **Flawed is not always subtle.** Some flawed solutions fail most of their task's tests. "Flawed" here means "fails at least one test", not "hard to spot".
- **Isolation.** Runs use temporary directories and subprocess timeouts, not a sandbox. Do not run untrusted code with these runners. The `Dockerfile` is provided but is not built or tested in CI.

## License

MIT, see [LICENSE](LICENSE).

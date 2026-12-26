# Changelog

## [Unreleased]

### Changed
- Documentation, generated reports and tests now describe the current contents: 100 core tasks (72 Python, 15 C++17, 13 TypeScript; 300 control runs, 713 test cases) and 30 bug-fix fixtures (360 control runs).
- `problem.md` rewritten for `py_23`-`py_72` and extended for the other 50 tasks so that each statement specifies what its tests enforce (signatures, input domain, edge cases, examples).
- `failure_analysis.md` for `py_23`-`py_72` replaced with task-specific analyses; the failing-test lists of all 100 analyses now match the tests that fail in `results/summary.json`, and a unit test enforces this.
- Comments and docstrings that named the defect were removed from all flawed solutions, from 20 fixture baselines and from the fixture patches. Behaviour is unchanged.
- `docs/MODEL_EVALUATION_STATUS.md` is now titled "Exploratory model runs" and states that no solve rate is claimed; its pass counts were recorded on baselines that still carried defect labels.
- Wording that described synthetic agreement statistics as reviewer agreement was removed. No human review has taken place.

### Added
- `runner/leak_check.py`: fails when a solver-visible file labels its defect or refers to the answer files. Both runners call it.
- `runner/compare_results.py` and a CI step that compares regenerated core results with the committed ones.
- CI job that runs the 360 fixture control runs and fails unless 0 valid patches are rejected and 0 negative controls are accepted.
- One test in `py_46_histogram_percentile` (`test_p95_of_10`): the existing tests did not exercise the rank defect of the flawed solution.

### Removed
- Superseded result files for the 15-fixture, 25-fixture and 47-task snapshots, and `docs/FP_FN_AND_ALT_SOLUTION_ANALYSIS.md` (stale).

## [1.1.0] - 2026-12-18

- 50 core tasks (22 Python, 15 C++17, 13 TypeScript), 150 control runs, 412 test cases.
- `runner/calibration.py`: implementations of Cohen's kappa, quadratic weighted kappa and Krippendorff's alpha with unit tests. The values in `docs/CALIBRATION_REPORT.md` are computed on a synthetic file of made-up ratings and are not measurements of reviewers.
- `tasks/python/_loader.py` registers loaded modules in `sys.modules` before executing them.

## [1.0.0] - 2026-12-18

- First version: 45 core tasks (20 Python, 13 C++17, 12 TypeScript), 135 control runs, 368 test cases, runner, reports and CI.

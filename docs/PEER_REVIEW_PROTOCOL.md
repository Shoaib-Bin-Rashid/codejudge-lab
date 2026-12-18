# Peer Review & Rubric Calibration Protocol

High-signal software engineering evaluation tasks require two independent checks before acceptance: **contract clarity** (no hidden assumptions in the prompt) and **grading reliability** (different reviewers score the same candidate consistently).

## 1. Pre-Submission Author Checklist
Before marking any task ready for peer review, the task author must verify:
- [ ] `problem.md` states exact function signatures, input/output types, error conditions, and every tested edge case explicitly.
- [ ] `reference` passes 100% of tests deterministically across repeated runs.
- [ ] `valid_alt` uses a meaningfully different algorithm or data structure and still passes 100% of tests (proving zero test overfitting).
- [ ] `flawed_subtle` passes at least the baseline happy-path tests while failing the documented edge-case tests.
- [ ] `rubric.md` uses observable binary/anchored criteria (no vague criteria like "clean code" without measurable anchors).
- [ ] `failure_analysis.md` pinpoints exact failing test names, root cause, real-world impact, and concrete fix.

## 2. Independent Peer Review Scorecard (10-Point Calibration Gate)

| Criterion | Weight | Pass Requirement |
| :--- | ---: | :--- |
| Specification Completeness | 2 pts | No requirement tested in `tests/` is omitted or ambiguous in `problem.md` |
| Discriminative Test Quality | 2 pts | Suite cleanly separates `valid_alt` (PASS) from `flawed_subtle` (FAIL) |
| Alternative Validity | 2 pts | `valid_alt` is genuinely distinct and idiomatic |
| Failure Realism | 2 pts | `flawed_subtle` reflects a plausible AI or junior-engineer mistake, not a contrived typo |
| Rubric Determinism | 2 pts | Two reviewers independently grading a blind candidate agree within <= 5% score delta |

**Acceptance Threshold:** `>= 9/10` with zero critical ambiguity defects.

## 3. Inter-Rater Calibration Record Template
Record independent review outcomes in pull requests or review logs using:

```markdown
### Review Record — <task_id>
- **Reviewer:** <handle / name>
- **Date:** <YYYY-MM-DD>
- **Specification Ambiguities Found:** <none | list>
- **Blind Score (valid_alt):** <score>/100
- **Blind Score (flawed_subtle):** <score>/100
- **Author vs. Reviewer Delta:** <points>
- **Disposition:** <APPROVED | REVISE_SPEC | REVISE_TESTS>
```

> **Note on Honest Status:** CodeJudge-Lab ships with this protocol ready for external peer review. External reviewer records should only be logged after independent human reviewers actually complete blind reviews on GitHub PRs.

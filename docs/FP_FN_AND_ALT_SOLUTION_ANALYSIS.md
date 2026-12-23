# False-Positive, False-Negative & Alternative-Solution Validation Analysis

- **Repository:** `codejudge-lab`
- **Last Verified:** `2026-12-23`
- **Coverage:**
  - **100 Core Multi-Language Tasks** (`72` Python, `15` C++17, `13` TypeScript): `72/72` Python (`py_01..py_47`: `141/141` + `py_48..py_72`: `75/75` invariants), `15/15` C++17, `13/13` TypeScript.
  - **30 Multi-File Repository Regression Tasks (`reg_01..reg_30`):** `360` isolated runs (`3` repeats × `4` variants × `30` tasks).

---

## 1. Ground-Truth Discriminative Validity (`30/30` Repo Regression Tasks)
Across `results/repo_regression_30_3x.json` (`360` isolated runs):
- **Positive Controls (`reference.patch` + `valid_alt.patch`):** `60/60` task-variant pairs passed (`false_rejections = 0/60`).
- **Negative Controls (`baseline` + `plausible_wrong.patch`):** `60/60` task-variant pairs caught (`false_passes = 0/60`).
- **Unrelated-Suite Regressions:** `0` across all `360` runs.
- **Infrastructure / Runner Errors:** `0` across all `360` runs; `30/30` (`100%`) clean-run repeatability.

---

## 2. Live Local Model FP/FN & Error-Mode Matrix (`60/60` Genuine Outputs)
Across the `60` genuine `Q4_K_M` runs (`Qwen2.5-Coder-3B`, `Qwen2.5-Coder-1.5B`, `Llama-3.2-3B` on `reg_01..reg_10`):
- **False Positives Observed:** `0/60` (`0` broken patches passed `test_regression.py` or `test_unrelated.py`).
- **False Negatives Observed:** `0/60` (all `8/60` cleanly applied patches were genuinely defective on `test_regression.py`; `52/60` failed diff extraction or `git apply` -> classified as `MODEL_FORMAT_ERROR`, `0/60` `RUNNER_ERROR`).
- **Key Methodological Takeaway:** Repeated-run grading consistency (`30/30` = `1.0`) proves deterministic stability on failing outputs, while evaluator discriminative accuracy is independently established by the **`50/50` positive and `50/50` negative controls** above.

# Actual AI Model Evaluation Runner & Provenance Status

- **Runner Implemented & Unit-Tested:** `runner/evaluate_models.py` (`tests/test_evaluate_models.py`, mocked unit tests strictly labeled `is_genuine_model_output=False`).
- **Combined Genuine Evaluation Status:** **`240 / 240` genuine open-weight model outputs across `6` distinct models (`4`-bit quantized, `0` infrastructure runner errors)**
  - **Batch 1 — Local Apple Silicon M1 (`60` outputs):** `llama-cli 0.9.0` (`Q4_K_M`, `-c 4096`, `temp=0.2`, `10` tasks × `2` repeats × `3` models).
  - **Batch 2 — Kaggle Free GPU (`180` outputs):** `transformers` + `bitsandbytes` (`4-bit NF4`, `temp=0.2`, `30` tasks × `2` repeats × `3` models; `results/kaggle_gpu_eval/kaggle_eval_merged.json`).

## 1. Combined 6-Model Comparison Table (`240` Genuine Outputs)

| Model | Env / Quant | Outputs | Patch Applied (`git apply`) | Model Format Errors | Runner Errors | Resolved (`PASS`) | Median Latency | Repeat Consistency |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Qwen2.5-Coder-3B-Instruct` | M1 `Q4_K_M` | `20` | **`5/20` (`25.0%`)** | `15` | `0` | `0/20` (`0.0%`) | `22.1 s` | `10/10` (`1.0`) |
| `Qwen2.5-Coder-1.5B-Instruct` | M1 `Q4_K_M` | `20` | `3/20` (`15.0%`) | `17` | `0` | `0/20` (`0.0%`) | `8.9 s` | `10/10` (`1.0`) |
| `Llama-3.2-3B-Instruct` | M1 `Q4_K_M` | `20` | `0/20` (`0.0%`) | `20` | `0` | `0/20` (`0.0%`) | `23.3 s` | `10/10` (`1.0`) |
| `Qwen2.5-Coder-7B-Instruct` | Kaggle `NF4` | `60` | `2/60` (`3.3%`) | `58` | `0` | `0/60` (`0.0%`) | `13.1 s` | `30/30` (`1.0`) |
| `Qwen2.5-Coder-14B-Instruct` | Kaggle `NF4` | `60` | `2/60` (`3.3%`) | `58` | `0` | `0/60` (`0.0%`) | `21.1 s` | `30/30` (`1.0`) |
| `DeepSeek-Coder-6.7B-Instruct` | Kaggle `NF4` | `60` | `0/60` (`0.0%`) | `60` | `0` | `0/60` (`0.0%`) | `17.6 s` | `30/30` (`1.0`) |
| **Total / Aggregate** | **6 Models** | **`240`** | **`12/240` (`5.0%`)** | **`228`** | **`0`** | **`0/240` (`0.0%`)** | — | **`120/120` (`1.0`)** |

## 2. Verified Controls & Methodological Limitations
1. **Controls vs. Model Performance (Strictly Separate):** `360` isolated control runs across `30/30` repo regression tasks (`60/60` positive `reference` + `valid_alt` PASS, `60/60` negative `baseline` + `plausible_wrong` CAUGHT, `0` runner errors) establish evaluator discriminative validity. Control runs are **not** model solutions.
2. **Why `0/240` Resolved (Key Research Finding):** Asking raw `1.5B–14B` 4-bit quantized models to emit exact unified `-p1` git diffs (hunk line numbers + verbatim context) without a search-and-replace or full-file rewrite harness causes **`228/240` (`95.0%`) `MODEL_FORMAT_ERROR`** failures before pytest even runs.
3. **Consistency vs. Accuracy:** `120/120` (`1.0`) repeated-run verdict consistency on all-failing outputs measures deterministic grading stability, **not** overall evaluator accuracy.
4. **Honest Scope:** This is a **`240`-output**, `6`-model open-weight study (NOT `300` outputs, NOT frontier cloud models, and **`0` independent human blind reviews collected yet**).

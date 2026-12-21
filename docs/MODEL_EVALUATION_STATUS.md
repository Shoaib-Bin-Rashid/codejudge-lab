# Actual AI Model Evaluation Runner & Provenance Status

- **Runner Implemented & Unit-Tested:** `runner/evaluate_models.py` (`tests/test_evaluate_models.py`, unit tests passing with mocked tests strictly labeled `is_genuine_model_output=False`).
- **Live 60-Output Evaluation Status:** **`VERIFIED-LOCAL` (`60/60` genuine local open-weight `Q4_K_M` model outputs evaluated on `2026-12-21`)**
  - **Execution Setup:** Sequential single-model execution via `/opt/homebrew/bin/llama-cli` (`0.9.0`, `-c 4096`, `temperature=0.2`, `-n 1024`) on Apple Silicon M1 (8 GB Unified Memory) across `10` repository regression tasks (`reg_01..reg_10` x `2` repeats per model = `60` total outputs).
  - **Provenance Artifacts:** `results/genuine_eval_m1_qwen2.5_coder_1.5b.json`, `results/genuine_eval_m2_qwen2.5_coder_3b.json`, `results/genuine_eval_m3_llama_3.2_3b.json`, and `results/genuine_eval_60_merged.json` (each record stamped `is_genuine_model_output=true` with `prompt_sha256`, `response_sha256`, and `latency_ms`).

## Model-Wise Comparison (Compact 1.5B-3B Local Models Only)

| Model (`Q4_K_M` GGUF) | Outputs | Diff Extracted | Patch Applied (`git apply`) | Resolved (`PASS`) | Median Latency | Consistency (`10` pairs) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `Qwen2.5-Coder-3B-Instruct-Q4_K_M` | `20` | `20/20` | **`5/20` (`25.0%`)** | `0/20` (`0.0%`) | `22,077 ms` | `10/10` (`1.0`) |
| `Qwen2.5-Coder-1.5B-Instruct-Q4_K_M` | `20` | `20/20` | `3/20` (`15.0%`) | `0/20` (`0.0%`) | `8,864 ms` | `10/10` (`1.0`) |
| `Llama-3.2-3B-Instruct-Q4_K_M` | `20` | `1/20` | `0/20` (`0.0%`) | `0/20` (`0.0%`) | `23,309 ms` | `10/10` (`1.0`) |
| **Total / Aggregate** | **`60`** | **`41/60`** | **`8/60` (`13.3%`)** | **`0/60` (`0.0%`)** | — | **`30/30` (`1.0`)** |

## Honest Failure-Mode & Limitation Disclosure
- **Scope Limitation:** These are **compact `1.5B–3B` 4-bit quantized local open-weight models**, NOT frontier cloud models (do not extrapolate to frontier capability).
- **Primary Failure Modes:**
  1. `Llama-3.2-3B` failed unified diff formatting (`19/20` outputs lacked valid `--- a/ ... +++ b/` headers; `1/20` failed `git apply`).
  2. `Qwen2.5-Coder-1.5B` and `3B` produced fenced diffs (`40/40`), but `32/40` failed `git apply` due to line-number/hunk-context drift, and the `8/40` cleanly applied patches failed the focused regression suite (`TEST_FAILURE`).
- **Grading Determinism:** Across all `30` repeated `(model, task)` pairs, isolated `git apply` + `pytest` grading achieved **`30/30` (`100%`)** verdict consistency with `0` unrelated-suite regressions.

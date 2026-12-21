# Actual AI Model Evaluation Runner & Provenance Status

- **Runner Implemented & Unit-Tested:** `runner/evaluate_models.py` (`tests/test_evaluate_models.py`, unit tests passing with mocked tests strictly labeled `is_genuine_model_output=False`).
- **Live 60-Output Evaluation Status:** **`VERIFIED-LOCAL` (`60/60` genuine local open-weight `Q4_K_M` model outputs evaluated on `2026-12-21`)**
  - **Execution Setup:** Sequential single-model execution via `/opt/homebrew/bin/llama-cli` (`0.9.0`, `-c 4096`, `temperature=0.2`, `-n 1024`) on Apple Silicon M1 (8 GB Unified Memory) across `10` repository regression tasks (`reg_01..reg_10` x `2` repeats per model = `60` total outputs).
  - **Provenance Artifacts:** `results/genuine_eval_m1_qwen2.5_coder_1.5b.json`, `results/genuine_eval_m2_qwen2.5_coder_3b.json`, `results/genuine_eval_m3_llama_3.2_3b.json`, and `results/genuine_eval_60_merged.json` (each original raw record preserved untouched with `is_genuine_model_output=true`, `prompt_sha256`, `response_sha256`, and `latency_ms`).

## 1. Model-Wise Comparison (Compact 1.5B-3B Local Models Only)

| Model (`Q4_K_M` GGUF) | Outputs | Diff Extracted | Patch Applied (`git apply`) | Model Format Errors | Infrastructure Runner Errors | Resolved (`PASS`) | Median Latency | Consistency (`10` pairs) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Qwen2.5-Coder-3B-Instruct-Q4_K_M` | `20` | `20/20` | **`5/20` (`25.0%`)** | `15` | `0` | `0/20` (`0.0%`) | `22,077 ms` | `10/10` (`1.0`) |
| `Qwen2.5-Coder-1.5B-Instruct-Q4_K_M` | `20` | `20/20` | `3/20` (`15.0%`) | `17` | `0` | `0/20` (`0.0%`) | `8,864 ms` | `10/10` (`1.0`) |
| `Llama-3.2-3B-Instruct-Q4_K_M` | `20` | `1/20` | `0/20` (`0.0%`) | `20` | `0` | `0/20` (`0.0%`) | `23,309 ms` | `10/10` (`1.0`) |
| **Total / Aggregate** | **`60`** | **`41/60`** | **`8/60` (`13.3%`)** | **`52`** | **`0`** | **`0/60` (`0.0%`)** | — | **`30/30` (`1.0`)** |

## 2. Forensic Audit of the 0% Resolution Rate & Benchmark Controls

1. **Positive & Negative Controls (`30/30` Verified):**
   - `reference.patch` (`reg_01..reg_10`): **`10/10` PASS** (`regression=PASS`, `unrelated=PASS`).
   - `valid_alt.patch` (`reg_01..reg_10`): **`10/10` PASS** (`regression=PASS`, `unrelated=PASS`).
   - `plausible_wrong.patch` (`reg_01..reg_10`): **`10/10` CAUGHT** (`regression=TEST_FAILURE`, `unrelated=PASS`).
   - Conclusion: `evaluate_patch_isolated()` and all 10 task test suites accurately accept valid fixes and reject subtle wrong fixes.
2. **Context Window & Prompt Truncation Check:**
   - All 10 task prompts (`build_candidate_prompt()`) measure **`1,639–2,914` chars (~`468–833` tokens)** against `-c 4096` and `-n 1024`. **Zero prompt truncation occurred.**
3. **Failure-Mode Taxonomy (`52` Format/Apply Errors, `8` Semantic Test Failures, `0` Runner Errors):**
   - **`Llama-3.2-3B`:** `19/20` lacked valid `--- a/ ... +++ b/` diff headers (`no_unified_diff`); `1/20` failed `git apply` (`corrupt_patch`).
   - **`Qwen2.5-Coder-1.5B` & `3B`:** `40/40` produced fenced diff blocks, but `32/40` failed `git apply` (`15` corrupt patch, `8` context mismatch / `does not apply`, `9` missing fragment header), and the `8/40` cleanly applied patches failed `test_regression.py` (`TEST_FAILURE`, `0` unrelated regressions).
   - **Taxonomy Fix:** Updated `runner/evaluate_models.py` so missing diffs and `git apply` failures classify as `MODEL_FORMAT_ERROR` rather than `RUNNER_ERROR` (`0/60` actual runner/infrastructure errors).
4. **Grading Consistency vs. Evaluator Accuracy Distinction (Critical Limitation):**
   - **`30/30` (`1.0`) repeated-run verdict consistency does NOT prove 100% evaluator accuracy.** When all `60` candidate outputs fail, repeated-run consistency only measures deterministic grading stability on failing outputs (`0` false positives observed). Discriminative accuracy on passing vs. failing patches is separately established by the **`10/10` positive and `10/10` negative controls** above.
   - **Model Scale Limitation:** These results reflect **compact `1.5B–3B` 4-bit quantized local open-weight models**, NOT frontier cloud models, and **0** stronger cloud/7B+ models have been evaluated yet.

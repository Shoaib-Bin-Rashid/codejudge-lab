# Exploratory model runs (arms differ in temperature and repeats; not a controlled comparison)

**No solve rate is claimed from these runs, and no human review of any model output exists.** This file documents raw outputs that are kept in `results/` so that the recorded numbers can be traced; it is not a result of the benchmark.

## Why these numbers must not be quoted as a result

1. **Contaminated inputs.** When the runs were recorded, the baseline source of 20 of the 30 fixtures (`reg_04`-`reg_10`, `reg_16`, `reg_17`, `reg_19`-`reg_24`, `reg_26`-`reg_30`) contained a comment such as `# BUG: ...` on or next to the defective line, and the prompt includes the baseline source. Every pass recorded on those fixtures is contaminated. The labels have since been removed and `runner/leak_check.py` now rejects them, but the runs have not been repeated.
2. **The arms are not comparable.** The two prompt formats were run with different settings, so a difference between them cannot be attributed to the prompt format:

   | | Arm A: unified diff | Arm B: full-file rewrite |
   | :--- | :--- | :--- |
   | Temperature | 0.2 | 0.0 |
   | Samples per fixture and model | 2 | 1 |
   | Outputs per model (30 fixtures) | 60 | 30 |
   | Extra information in the prompt | all baseline files, no location hint | only the one file to rewrite, which the script picks from `reference.patch`, so the defect location is given to the model |

3. **Small models, small fixtures.** Models are 1.5B-14B open-weight models with 4-bit quantisation. Fixtures are a few files each with one or two regression tests.
4. **No review.** Outputs were graded only by the fixture tests. Nobody has read them.

## What was recorded

All counts below are copied from the committed files and are raw data only.

**Arm A, unified diff, temperature 0.2, 2 samples.** Files: `results/genuine_eval_60_merged.json` (3 models, fixtures `reg_01`-`reg_10`, llama-cli on an 8 GB M1) and `results/kaggle_gpu_eval/kaggle_eval_merged.json` (3 models, 30 fixtures, Kaggle GPU).

| Model | Quantisation | Outputs | Patch applied | Passed fixture tests |
| :--- | :--- | ---: | ---: | ---: |
| Qwen2.5-Coder-3B-Instruct | Q4_K_M | 20 | 5 | 0 |
| Qwen2.5-Coder-1.5B-Instruct | Q4_K_M | 20 | 3 | 0 |
| Llama-3.2-3B-Instruct | Q4_K_M | 20 | 0 | 0 |
| Qwen2.5-Coder-7B-Instruct | NF4 | 60 | 2 | 0 |
| Qwen2.5-Coder-14B-Instruct | NF4 | 60 | 2 | 0 |
| DeepSeek-Coder-6.7B-Instruct | NF4 | 60 | 0 | 0 |

Almost all outputs in this arm failed before any test ran (no diff extracted, or `git apply` failed), so this arm mostly measured whether the model emits a well-formed diff.

**Arm B, full-file rewrite, temperature 0.0, 1 sample.** File: `results/kaggle_fullfile_eval/fullfile_eval_merged.json` (3 models, 30 fixtures, Kaggle GPU).

| Model | Outputs | Passed fixture tests | Of those, on fixtures whose baseline carried a defect label |
| :--- | ---: | ---: | ---: |
| Qwen2.5-Coder-14B-Instruct | 30 | 22 | 16 |
| Qwen2.5-Coder-7B-Instruct | 30 | 15 | 13 |
| DeepSeek-Coder-6.7B-Instruct | 30 | 14 | 14 |
| All three | 90 | 51 | 43 |

Across the three models, 43 of the 51 passes are on the 20 fixtures whose baseline carried a defect label (43 of 60 outputs passed there), and 8 are on the 10 fixtures without a label (8 of 30 outputs). This split is why the pass counts are treated as contaminated.

## What would be needed for a real measurement

- Re-run on the current, label-free baselines.
- Use the same temperature, the same number of samples and the same information in the prompt for every arm.
- Report per-fixture outcomes with confidence intervals, and have a second person review a sample of passing and failing outputs.

None of this has been done.

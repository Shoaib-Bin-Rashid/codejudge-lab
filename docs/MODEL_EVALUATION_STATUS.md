# Actual AI Model Evaluation Runner & Provenance Status

- **Combined Genuine Evaluation Status:** **`330` genuine open-weight model outputs across `6` distinct models and `2` patch harnesses (`0` fabricated outputs, `0` blind human reviews yet)**
  - **Harness v1 — Raw Unified `-p1` Git Diff (`240` outputs):** `60` local Apple M1 (`Q4_K_M`, `1.5B–3B`) + `180` Kaggle GPU (`4-bit NF4`, `6.7B–14B`).
  - **Harness v2 — Full-File Python Rewrite (`90` outputs):** Same `3` stronger Kaggle GPU models (`4-bit NF4`, greedy `temp=0.0`, `reg_01..reg_30`, `results/kaggle_fullfile_eval/fullfile_eval_merged.json`).

## 1. Controlled Harness Ablation: Raw Unified Diff vs. Full-File Rewrite (`6.7B–14B` NF4, `30` Tasks)

| Model (`4-bit NF4`, Kaggle GPU) | v1: Raw `-p1` Diff (`60` runs) | v2: Full-File Rewrite (`30` runs) | v2 Unrelated Regressions | v2 Runner/Syntax Errs | Delta |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Qwen2.5-Coder-14B-Instruct`** | `0/60` (`0.0%`, `58` format errs) | **`22/30` (`73.3%`, `0` format errs)** | `0` | `0` | **`+73.3 pts`** |
| **`Qwen2.5-Coder-7B-Instruct`** | `0/60` (`0.0%`, `58` format errs) | **`15/30` (`50.0%`, `0` format errs)** | `1` | `0` | **`+50.0 pts`** |
| **`DeepSeek-Coder-6.7B-Instruct`** | `0/60` (`0.0%`, `60` format errs) | **`14/30` (`46.7%`, `0` format errs)** | `2` | `3` | **`+46.7 pts`** |
| **Combined (`3` Models)** | **`0/180` (`0.0%`)** | **`51/90` (`56.7%`, `90/90` extracted)** | **`3`** | **`3`** | **`+56.7 pts`** |

## 2. Full Harness v1 Summary (`240` Outputs, `6` Models, Raw `-p1` Diff)

| Model | Env / Quant | Outputs | Patch Applied | Format Errors | Runner Errors | Resolved | Repeat Consistency |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Qwen2.5-Coder-3B-Instruct` | M1 `Q4_K_M` | `20` | `5/20` (`25.0%`) | `15` | `0` | `0/20` | `10/10` |
| `Qwen2.5-Coder-1.5B-Instruct` | M1 `Q4_K_M` | `20` | `3/20` (`15.0%`) | `17` | `0` | `0/20` | `10/10` |
| `Llama-3.2-3B-Instruct` | M1 `Q4_K_M` | `20` | `0/20` (`0.0%`) | `20` | `0` | `0/20` | `10/10` |
| `Qwen2.5-Coder-7B-Instruct` | Kaggle `NF4` | `60` | `2/60` (`3.3%`) | `58` | `0` | `0/60` | `30/30` |
| `Qwen2.5-Coder-14B-Instruct` | Kaggle `NF4` | `60` | `2/60` (`3.3%`) | `58` | `0` | `0/60` | `30/30` |
| `DeepSeek-Coder-6.7B-Instruct` | Kaggle `NF4` | `60` | `0/60` (`0.0%`) | `60` | `0` | `0/60` | `30/30` |

## 3. Key Evaluation Engineering Finding & Limitations
- **Why Harness Choice Dominates Scores:** Raw unified `-p1` diff prompting confounded formatting compliance with coding ability (`0.0%` across `240` outputs). Switching to full-file Python rewrites eliminated format errors (`0/90`) and recovered clear model ranking (`14B` `73.3%` > `7B` `50.0%` > `6.7B` `46.7%`).
- **Scope Limitations:** Tested on single-file targets inside 30 multi-file repo fixtures with compact-to-mid open-weight `4-bit` models (`1.5B–14B`). Does **not** measure frontier cloud models, multi-file coordinated edits, or independent human blind reviews (`0/2` engineers collected yet).

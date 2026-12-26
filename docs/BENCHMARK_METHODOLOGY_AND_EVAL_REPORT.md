# CodeJudge-Lab — Benchmark Methodology & Evaluation Report

- **Repository:** `Shoaib-Bin-Rashid/codejudge-lab`
- **Last Verified:** `2026-12-19`
- **Purpose:** Transparent methodology, exact denominators, task provenance, grading separation, and known blind spots for reviewers auditing CodeJudge-Lab.

---

## 1. Benchmark Architecture & Exact Denominators

CodeJudge-Lab contains **two strictly separated suites** (never aggregated into a single inflated total):

### Suite A — Multi-Language Single-Module Coding Benchmark (`100` Tasks)
- **Languages:** `72` Python 3 (`pytest`), `15` C++17 (`clang++ -O2`), `13` TypeScript (`tsc --strict`, `Vitest`).
- **Decomposed Checks:** `477` pytest functions + `104` Vitest tests = **`581` test functions**, plus **`131` C++17 `CHECK` assertions** (and **`25` harness/calibration/model-runner meta-tests**).
- **Verified Synthetic Implementation Matrix (`300` runs):** `100` reference solutions (`100/100` PASS), `100` valid alternative solutions (`100/100` PASS), and `100` synthetic subtly flawed candidates (`100/100` CAUGHT).
- **Pass-Rate Blindness Finding:** `95/100` (`95.0%`) subtly flawed candidates pass `>= 50%` of naive unit tests (up to `83.3%`) while failing targeted edge-case or security invariants.

### Suite B — Multi-File Repository-Level Regression Benchmark (`15` Tasks)
Every task ships a multi-file `baseline/`, `problem.md`, `acceptance_criteria.md`, `eval_tests/` (`test_regression.py` + `test_unrelated.py`), and `solutions/` (`reference.patch`, `valid_alt.patch`, `plausible_wrong.patch`, `rubric.md`, `metadata.json`).

**Strict Provenance Classification (`15` Tasks):**
| Provenance Category | Count | Task IDs & Upstream Sources |
| :--- | :---: | :--- |
| **Authentic External Open-Source Historical Bugs** | **5** | `reg_11`..`reg_14` (`RsaCtfTool/RsaCtfTool` `b0b176f`, MIT); `reg_15` (`volatilityfoundation/volatility3` `51f0a308`, VSL-1.0) |
| **Authentic Internal Historical Bug Fixes** | **3** | `reg_01` (`ml-leakage-audit-kit` `ad8035b`, MIT); `reg_02` (`codejudge-lab` `92a3d6a`, MIT); `reg_06` (`sql-systems-eval-lab` `b98a7f8`, MIT) |
| **Reconstructed Multi-File Domain Fixtures** | **7** | `reg_03` (`qa-acceptance-lab`), `reg_04` (`security-reporting-qa-showcase`), `reg_05` (LWW timezone sync), `reg_07` (`ctf-evaluation-methodology`), `reg_08` (`MacPulse`), `reg_09` (`agent-powerpack-skills`), `reg_10` (`engineering-design-and-debugging-lab`) |

**How the `180` Isolated Runs Denominator Is Calculated (`evaluate_repo_regression.py --repeats 3`):**
- `15` tasks × `4` states (`baseline`, `reference.patch`, `valid_alt.patch`, `plausible_wrong.patch`) × `3` clean isolated temporary-directory repeats = **`180` isolated execution runs**.
- Per clean pass (`60` runs):
  - Baseline must FAIL regression tests and PASS unrelated tests (`15/15`).
  - Reference + Valid Alternative (`30` checks) must PASS both regression and unrelated tests -> **False Rejections = `0/30`**.
  - Baseline + Plausible Wrong (`30` checks) must FAIL regression tests -> **False Passes = `0/30`**.
  - Unrelated regressions = `0`; Runner/patch-apply errors = `0`.

---

## 2. Candidate vs. Reference Isolation (`runner/evaluate_models.py`)

When evaluating external LLM outputs via `runner/evaluate_models.py`:
1. **Prompt Isolation:** `build_candidate_prompt()` reads ONLY `problem.md`, `acceptance_criteria.md`, and `baseline/` source files. `solutions/` (patches, rubrics) and `eval_tests/` are strictly excluded from prompts.
2. **Cryptographic Provenance:** Every evaluated output records `model_name`, `model_version`, `provider`, `temperature`, `prompt_sha256`, `response_sha256`, `patch_sha256`, timestamp, and `is_genuine_model_output` boolean flag.
3. **Sandbox Execution:** Candidate unified diffs are applied via `git apply` inside a fresh temporary copy of `baseline/` and executed against `eval_tests/` with timeouts.

---

## 3. Honest Status of Live Model Runs & Human Reviews

- **Genuine Live Model Evaluations (`B2`):** **`0 / 60` (`BLOCKED`)** as of `2026-12-19`. Local `ollama` is not installed, `0` `.gguf` weights exist for `/opt/homebrew/bin/llama-cli`, and paid API keys are not used in offline automated runs. Unit tests in `tests/test_evaluate_models.py` run strictly on labeled mocks (`is_genuine_model_output=False`) and are **never** counted as real model outputs.
- **Independent Blind Human Reviewers (`B3`):** **`0 / 2` (`HUMAN`)** as of `2026-12-19`. Calibration numbers in `docs/CALIBRATION_REPORT.md` use an explicitly labeled synthetic demonstration fixture (`calibration_annotations.jsonl`) to verify Cohen's kappa, QWK, Krippendorff's alpha, and position-bias math.

---

## 4. Known Limitations & Blind Spots

1. **Compact Isolated Reproductions:** External OSS tasks (`reg_11`..`reg_15`) isolate the minimal failing multi-file module rather than cloning multi-hundred-megabyte upstream trees, ensuring fast deterministic local runs without network fetches.
2. **Test-Suite Blind Spots:** Passing `eval_tests/` proves absence of tested failure modes, not formal functional equivalence across arbitrary undocumented edge cases.
3. **Local Execution Boundary:** Local runner uses temporary directory isolation and subprocess timeouts rather than kernel-level seccomp/network namespaces; untrusted live LLM outputs should be executed inside the included Docker image with `--network none`.

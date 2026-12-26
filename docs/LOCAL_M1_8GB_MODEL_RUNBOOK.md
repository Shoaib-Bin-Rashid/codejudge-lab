# Local Free Model Execution Runbook — MacBook Air M1 (8 GB RAM)

> This runbook describes how the exploratory runs in `docs/MODEL_EVALUATION_STATUS.md` were produced on an 8 GB machine. Those runs are not a controlled comparison and no solve rate is claimed from them.

> **Target:** Execute **60 genuine CodeJudge-Lab evaluations** (`10` repo regression tasks × `3` compact open-weight coding models × `2` samples) and **Agent Evaluation Studio** runs with zero paid API cost and zero swap thrashing on Apple Silicon M1 8 GB Unified Memory.

## 1. Memory-Safe Model Selection (M1 8 GB Ceiling)
Load **strictly ONE model at a time** (shut down the previous model server before loading the next) so peak RSS stays `<= 3.2 GB`:

| Slot | Model (4-bit `Q4_K_M` GGUF) | Disk / RAM Footprint | Context (`-c`) | Why Selected |
| :---: | :--- | :---: | :---: | :--- |
| 1 | `Qwen2.5-Coder-3B-Instruct-Q4_K_M.gguf` | ~2.0 GB / ~2.6 GB | `4096` | Strong compact Python/TS patch generator |
| 2 | `Llama-3.2-3B-Instruct-Q4_K_M.gguf` | ~2.0 GB / ~2.6 GB | `4096` | Distinct model family for cross-model comparison |
| 3 | `Qwen2.5-Coder-1.5B-Instruct-Q4_K_M.gguf` | ~1.1 GB / ~1.6 GB | `4096` | Fast contrast baseline exposing smaller-model failure modes |

*(Optional alternative: install Ollama via `brew install ollama` and pull `qwen2.5-coder:3b`, `llama3.2:3b`, `qwen2.5-coder:1.5b` — run `ollama stop <model>` between runs to flush RAM.)*

## 2. Step-by-Step Execution Using Already-Installed `/opt/homebrew/bin/llama-cli`

### Step A — Download GGUF Weights (Outside Git Repos)
```bash
mkdir -p ~/Models/gguf
# Download the 3 Apache-2.0 / Llama-3.2 GGUF files from Hugging Face into ~/Models/gguf/
```

### Step B — Run 60 Genuine CodeJudge Evaluations Sequentially (20 Runs per Model)
`runner/evaluate_models.py` automatically builds candidate-only prompts (excluding `solutions/` and `eval_tests/`), records SHA-256 hashes (`prompt_sha256`, `response_sha256`), applies unified diffs inside isolated temp dirs, runs pytest, and logs `is_genuine_model_output: true`.

```bash
cd codejudge-lab

# Model 1 (20 genuine runs: 10 tasks x 2 samples)
python3 runner/evaluate_models.py \
  --provider llama-cli \
  --model ~/Models/gguf/Qwen2.5-Coder-3B-Instruct-Q4_K_M.gguf \
  --model-label "qwen2.5-coder-3b-q4km" \
  --tasks 10 --samples 2 --temperature 0.2 \
  --out results/genuine_model_eval_m1.jsonl

# Model 2 (20 genuine runs)
python3 runner/evaluate_models.py \
  --provider llama-cli \
  --model ~/Models/gguf/Llama-3.2-3B-Instruct-Q4_K_M.gguf \
  --model-label "llama-3.2-3b-q4km" \
  --tasks 10 --samples 2 --temperature 0.2 \
  --out results/genuine_model_eval_m2.jsonl

# Model 3 (20 genuine runs)
python3 runner/evaluate_models.py \
  --provider llama-cli \
  --model ~/Models/gguf/Qwen2.5-Coder-1.5B-Instruct-Q4_K_M.gguf \
  --model-label "qwen2.5-coder-1.5b-q4km" \
  --tasks 10 --samples 2 --temperature 0.2 \
  --out results/genuine_model_eval_m3.jsonl
```

### Step C — Honest Reporting Gate
- Merge the 3 JSONL files (`60` genuine outputs total) and generate the model comparison, grading consistency, and FP/FN report.
- Always state exact model names (`1.5B–3B Q4_K_M local open-weight models`) — **never** misrepresent compact local models as frontier cloud models.
- Monitor memory during runs with `sysctl vm.swapusage`; close browser tabs before launching `llama-cli`.

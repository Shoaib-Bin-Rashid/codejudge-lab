# Actual AI Model Evaluation Runner & Provenance Status

- **Runner Implemented & Unit-Tested:** `runner/evaluate_models.py` (`tests/test_evaluate_models.py`, `4/4` unit tests passing using strictly labeled `is_genuine_model_output=False` mocks).
- **Capabilities Verified:**
  - Candidate-only prompt builder (excludes `solutions/` and `eval_tests/`)
  - Unified `-p1` diff extractor + isolated temporary workspace `git apply` + focused/unrelated `pytest` classification (`PASS`, `TEST_FAILURE`, `RUNNER_ERROR`)
  - Cryptographic provenance fields (`prompt_sha256`, `response_sha256`, `model_version`, `temperature`, `latency_ms`, `is_genuine_model_output`)
  - Model-wise pass@1 comparison, repeated-run grading consistency, and judge FP/FN matrix with explicit denominators
- **Live 60-Output Evaluation Status:** **`BLOCKED` (0 genuine model outputs evaluated; zero outputs fabricated)**
  - Local check (`2026-12-19`): `ollama` not installed; `/opt/homebrew/bin/llama-cli` installed but `0` `.gguf` weights on disk; no paid API calls authorized under `MERCOR-PLAN.md`.
- **1-Command Execution Once Local Weights or Authorized Key Are Present (60 Outputs = 10 Tasks x 3 Models x 2 Repeats):**
  ```bash
  # Example with local Ollama models (zero API cost):
  ollama pull qwen2.5-coder:7b
  python3 runner/evaluate_models.py --provider ollama --model qwen2.5-coder:7b --repeats 2 --output results/eval_qwen25.json

  # Example with local GGUF via installed /opt/homebrew/bin/llama-cli:
  python3 runner/evaluate_models.py --provider llama-cli --model /path/to/model.gguf --repeats 2 --output results/eval_local.json

  # Example with user-authorized OpenAI-compatible endpoint:
  OPENAI_API_KEY=... python3 runner/evaluate_models.py --provider openai-compat --model <model_id> --repeats 2 --output results/eval_api.json
  ```

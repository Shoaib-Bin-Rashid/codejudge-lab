1. Reject `float('nan')` and `float('inf')` with `ValueError` without truncating or corrupting the existing config file.
2. Reject non-JSON-serializable objects (e.g. `object()`) while leaving the existing config file bit-for-bit intact.
3. Valid configs MUST persist cleanly and round-trip via `load_config()`.

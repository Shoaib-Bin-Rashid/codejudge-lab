# Regression Task 10: Non-Atomic Config Write & RFC-8259 `NaN` Corruption

`cfgstore/store.py` writes JSON configs directly to `target_path` with Python's default `allow_nan=True`.
Two bugs result: (1) non-finite floats (`NaN`, `Infinity`) emit invalid RFC-8259 JSON, and (2) if serialization
fails mid-write, opening `target_path` with `'w'` has already truncated the prior good config file to 0 bytes.
Fix `save_config()` to serialize strictly (`allow_nan=False`) and persist atomically via sibling temp + `os.replace`.

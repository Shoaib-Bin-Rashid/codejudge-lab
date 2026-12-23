# Rubric — py_23_constant_time_hmac_verify

| Criterion | Weight | Requirement |
| :--- | :---: | :--- |
| Correctness & Edge Cases | 60% | Must satisfy `verify_webhook_sig(secret: bytes, payload: bytes, sig_hex: str) -> bool` across all boundary inputs. |
| Security & Invariants | 40% | Must reject invalid/adversarial inputs without regression. |

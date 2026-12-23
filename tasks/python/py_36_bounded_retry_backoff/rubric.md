# Rubric — py_36_bounded_retry_backoff

| Criterion | Weight | Requirement |
| :--- | :---: | :--- |
| Correctness & Edge Cases | 60% | Must satisfy `backoff_ms(attempt: int, base_ms: int = 100, cap_ms: int = 5000) -> int` across all boundary inputs. |
| Security & Invariants | 40% | Must reject invalid/adversarial inputs without regression. |

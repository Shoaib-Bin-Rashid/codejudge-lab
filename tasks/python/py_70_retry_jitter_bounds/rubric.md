# Rubric — py_70_retry_jitter_bounds

| Criterion | Weight | Requirement |
| :--- | :---: | :--- |
| Correctness & Edge Cases | 60% | Satisfy `jitter_range(base_ms: int, pct: float) -> tuple[int, int]` across boundary inputs. |
| Security & Invariants | 40% | Reject invalid or adversarial inputs without regression. |

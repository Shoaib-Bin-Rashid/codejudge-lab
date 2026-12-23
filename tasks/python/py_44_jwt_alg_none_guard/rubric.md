# Rubric — py_44_jwt_alg_none_guard

| Criterion | Weight | Requirement |
| :--- | :---: | :--- |
| Correctness & Edge Cases | 60% | Must satisfy `validate_jwt_header(b64_header: str, allowed: set[str]) -> dict` across all boundary inputs. |
| Security & Invariants | 40% | Must reject invalid/adversarial inputs without regression. |

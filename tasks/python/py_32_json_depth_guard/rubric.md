# Rubric — py_32_json_depth_guard

| Criterion | Weight | Requirement |
| :--- | :---: | :--- |
| Correctness & Edge Cases | 60% | Must satisfy `parse_json_bounded(raw: str, max_depth: int = 8)` across all boundary inputs. |
| Security & Invariants | 40% | Must reject invalid/adversarial inputs without regression. |

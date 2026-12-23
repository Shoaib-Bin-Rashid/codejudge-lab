# Rubric — py_37_sql_like_escape

| Criterion | Weight | Requirement |
| :--- | :---: | :--- |
| Correctness & Edge Cases | 60% | Must satisfy `escape_like(term: str, esc: str = '\\') -> str` across all boundary inputs. |
| Security & Invariants | 40% | Must reject invalid/adversarial inputs without regression. |

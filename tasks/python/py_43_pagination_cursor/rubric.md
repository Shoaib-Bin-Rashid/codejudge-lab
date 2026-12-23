# Rubric — py_43_pagination_cursor

| Criterion | Weight | Requirement |
| :--- | :---: | :--- |
| Correctness & Edge Cases | 60% | Must satisfy `keyset_page(rows: list[dict], after_id: int | None, limit: int)` across all boundary inputs. |
| Security & Invariants | 40% | Must reject invalid/adversarial inputs without regression. |

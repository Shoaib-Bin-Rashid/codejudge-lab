# Rubric — py_24_rfc3339_utc_parser

| Criterion | Weight | Requirement |
| :--- | :---: | :--- |
| Correctness & Edge Cases | 60% | Must satisfy `parse_utc(ts: str) -> datetime` across all boundary inputs. |
| Security & Invariants | 40% | Must reject invalid/adversarial inputs without regression. |

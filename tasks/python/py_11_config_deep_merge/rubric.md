# Grading Rubric — py_11_config_deep_merge (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Deep immutability | 35 | Neither `base` nor `override` (nor their nested lists/dicts) share mutable refs with result |
| Directive precision | 30 | `__delete__` only deletes when strictly `True`; `__append__` copies cleanly |
| Recursive merge & type replacement | 25 | Nested dicts merge recursively; plain lists replace; scalar/dict overrides work |
| Edge cases | 10 | Deleting missing keys and appending onto missing/non-list keys |

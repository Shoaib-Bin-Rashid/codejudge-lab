# Grading Rubric — cpp_11_base64url_codec (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| RFC 4648 Section 3.5 non-canonical bit rejection | 40 | Rejects non-zero trailing pad bits (`"Zh"`, `"Zm9"`) to prevent token malleability |
| Unpadded URL-safe encoding & roundtrip | 35 | Exact `-`/`_` alphabet without `'='` across all length mod 3 classes |
| Strict alphabet & length validation | 25 | Rejects `'='`, `'+'`, `'/'`, and `len % 4 == 1` |

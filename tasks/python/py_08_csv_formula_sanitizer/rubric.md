# Grading Rubric — py_08_csv_formula_sanitizer (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Whitespace-hardened formula defense | 35 | Catches leading space/tab/CR/LF before `=+-@` as well as direct triggers |
| Numeric type preservation | 20 | Genuine numeric negatives (`-450`) remain unquoted numbers while string `"-1+1"` is neutralized |
| RFC 4180 quoting & escaping | 25 | Escapes embedded `"` as `""` and quotes cells containing `,`, `"`, ``, `
`; CRLF terminators |
| Header sanitization & validation | 20 | Sanitizes headers too; raises `ValueError` on column count mismatch |

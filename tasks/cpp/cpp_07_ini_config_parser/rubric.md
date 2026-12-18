# Grading Rubric — cpp_07_ini_config_parser (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Quote-aware comment parsing | 40 | Preserves `#` and `;` inside `"..."` values while stripping trailing comments outside quotes |
| Escape & inner-whitespace fidelity | 30 | Unescapes `"` / `\` and preserves leading/trailing whitespace inside double quotes |
| Strict syntax diagnostics | 30 | Throws `std::runtime_error` on unclosed sections, unclosed quotes, or trailing garbage |

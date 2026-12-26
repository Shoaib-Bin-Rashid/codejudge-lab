# Failure Analysis — py_33_redact_bearer_tokens

## Defect in `candidates/flawed_subtle.py`
The function replaces one fixed string, `Authorization: Bearer secret`. Any other token value, and any other letter case of the header, is left in the log.

## Exposing Input
- `redact_auth('Authorization: Bearer tok123.abc')`: reference `'Authorization: Bearer [REDACTED]'`, flawed solution `'Authorization: Bearer tok123.abc'`.
- `redact_auth('authorization: bearer xyz')`: reference `'authorization: bearer [REDACTED]'`, flawed solution `'authorization: bearer xyz'`.

## Failing Benchmark Tests
- `test_dynamic_token`
- `test_lowercase_header`

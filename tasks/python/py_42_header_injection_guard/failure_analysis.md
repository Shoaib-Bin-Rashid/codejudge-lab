# Failure Analysis — py_42_header_injection_guard

## Defect in `candidates/flawed_subtle.py`
Line feeds are replaced with spaces instead of the value being rejected, carriage returns and NUL characters pass through untouched, and surrounding whitespace is not trimmed. A value containing `\r` can still start a new header line on a lenient parser.

## Exposing Input
- `safe_header_value('ok\rX-Evil: 1')`: reference raises `ValueError`, flawed solution `'ok\rX-Evil: 1'`.
- `safe_header_value('ok\nX-Evil: 1')`: reference raises `ValueError`, flawed solution `'ok X-Evil: 1'`.

## Failing Benchmark Tests
- `test_trim`
- `test_cr_rejected`
- `test_lf_rejected`

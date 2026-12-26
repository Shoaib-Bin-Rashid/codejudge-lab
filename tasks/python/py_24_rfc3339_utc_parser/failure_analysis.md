# Failure Analysis — py_24_rfc3339_utc_parser

## Defect in `candidates/flawed_subtle.py`
A timestamp without an offset is given `tzinfo=UTC` with `replace()` instead of being rejected, so local wall-clock times and date-only strings are silently read as UTC.

## Exposing Input
- `parse_utc('2026-12-01T10:00:00')`: reference raises `ValueError`, flawed solution `datetime.datetime(2026, 12, 1, 10, 0, tzinfo=datetime.timezone.utc)`.
- `parse_utc('2026-12-01')`: reference raises `ValueError`, flawed solution `datetime.datetime(2026, 12, 1, 0, 0, tzinfo=datetime.timezone.utc)`.

## Failing Benchmark Tests
- `test_naive_rejected`
- `test_date_only_rejected`

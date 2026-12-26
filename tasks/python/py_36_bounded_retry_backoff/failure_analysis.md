# Failure Analysis — py_36_bounded_retry_backoff

## Defect in `candidates/flawed_subtle.py`
The value `base_ms * 2 ** attempt` is returned without applying `cap_ms` and without validating the arguments, so delays grow without bound and a negative attempt returns a fractional delay instead of raising.

## Exposing Input
- `backoff_ms(100, 100, 5000)`: reference `5000`, flawed solution `126765060022822940149670320537600`.
- `backoff_ms(-1)`: reference raises `ValueError`, flawed solution `50.0`.

## Failing Benchmark Tests
- `test_capped`
- `test_neg_rejected`

# Failure Analysis — py_27_token_bucket_limiter

## Defect in `candidates/flawed_subtle.py`
Refill adds tokens without capping at `capacity`, so an idle bucket accumulates an unbounded burst. There is also no check that `now` moves forward, so a backward clock is accepted (and subtracts tokens), and the constructor does not validate its arguments.

## Exposing Input
```python
tb = TokenBucket(2, 10)
[tb.allow(100), tb.allow(100), tb.allow(100)]
```
- Last line: reference `[True, True, False]`, flawed solution `[True, True, True]`.
```python
tb = TokenBucket(2, 1)
tb.allow(5.0)
tb.allow(4.0)
```
- Last line: reference raises `ValueError`, flawed solution `True`.

## Failing Benchmark Tests
- `test_capacity_capped`
- `test_clock_regression_rejected`

# Failure Analysis — py_53_luhn_check

## Defect in `candidates/flawed_subtle.py`
The digits are summed as they are; the doubling of every second digit is missing. A valid number such as `79927398713` (plain digit sum 65) is rejected, and any string whose plain digit sum is a multiple of 10 is accepted. The minimum length of two digits is not enforced either.

## Exposing Input
- `is_valid_luhn('79927398713')`: reference `True`, flawed solution `False`.
- `is_valid_luhn('0')`: reference `False`, flawed solution `True`.

## Failing Benchmark Tests
- `test_short`
- `test_real_luhn`

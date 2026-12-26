# Failure Analysis — py_31_ipv4_private_filter

## Defect in `candidates/flawed_subtle.py`
The check is a text prefix test for `10.`, `127.` and `192.168.` only. `172.16.0.0/12` and the link-local range `169.254.0.0/16` (cloud metadata) are reported as public, and strings that are not IP addresses also return `True`.

## Exposing Input
- `is_public_ipv4('172.16.0.5')`: reference `False`, flawed solution `True`.
- `is_public_ipv4('169.254.169.254')`: reference `False`, flawed solution `True`.

## Failing Benchmark Tests
- `test_172_16`
- `test_metadata_169`

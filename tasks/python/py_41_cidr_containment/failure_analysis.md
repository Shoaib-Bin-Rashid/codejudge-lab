# Failure Analysis — py_41_cidr_containment

## Defect in `candidates/flawed_subtle.py`
Membership is decided by checking that the address text starts with the first three octets of the CIDR's network address. The prefix length is never used, so every block behaves like a /24 (or wider, since `10.0.1` also prefixes `10.0.10.x`), and invalid addresses are not rejected.

## Exposing Input
- `ip_in_cidrs('10.0.1.200', ['10.0.1.0/25'])`: reference `False`, flawed solution `True`.
- `ip_in_cidrs('10.0.1.2', ['10.0.1.1/32'])`: reference `False`, flawed solution `True`.

## Failing Benchmark Tests
- `test_slash_25`
- `test_host_32`

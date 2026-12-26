# Failure Analysis — py_68_redact_ipv4

## Defect in `candidates/flawed_subtle.py`
The function replaces the single fixed address `192.168.1.5`. Every other address in a log line is left unmasked.

## Exposing Input
- `mask_ipv4_logs('from 10.20.30.40')`: reference `'from 10.20.30.xxx'`, flawed solution `'from 10.20.30.40'`.
- `mask_ipv4_logs('1.2.3.4 -> 5.6.7.8')`: reference `'1.2.3.xxx -> 5.6.7.xxx'`, flawed solution `'1.2.3.4 -> 5.6.7.8'`.

## Failing Benchmark Tests
- `test_any_ip`
- `test_multi`

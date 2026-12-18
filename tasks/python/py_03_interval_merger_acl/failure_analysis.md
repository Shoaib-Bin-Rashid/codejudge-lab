# Failure Analysis — py_03_interval_merger_acl

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Adjacent ranges `(80, 80)` and `(81, 82)` are not coalesced because the merge check uses `s <= pe` instead of `s <= pe + 1`.
2. When a `DENY` rule clips the left side of an `ALLOW` interval, the code emits `(d_e, a_e)` instead of `(d_e + 1, a_e)`, **leaving the denied boundary port `d_e` exposed** (a classic firewall ACL security bug).

## Failing Benchmark Tests
- `test_adjacent_allows_merged`
- `test_deny_trims_left_boundary_exact`
- `test_full_coverage_and_boundary_ports`

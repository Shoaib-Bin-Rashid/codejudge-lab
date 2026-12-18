# Failure Analysis — `py_21_cidr_acl_firewall`

## Defect Summary
`candidates/flawed_subtle.py` passes basic single-rule IPv4/IPv6 allow/deny tests (`5/8 = 62.5%`), but violates two high-severity network security invariants:
1. **Insertion-Order Shadowing:** Returning the first matching rule allows a broad `10.0.0.0/8 ALLOW` rule inserted earlier to shadow a specific `10.20.30.40/32 DENY` rule added later, and violates explicit-deny dominance on equal-prefix ties.
2. **IPv4-Mapped IPv6 Policy Bypass:** Skipping `addr.ipv4_mapped` causes `::ffff:10.0.0.99` to be treated as IPv6, bypassing IPv4 rules completely on dual-stack sockets.

## Failing Benchmark Tests & Remediation
Caught deterministically by `test_longest_prefix_match_beats_earlier_broad_allow`, `test_equal_prefix_and_priority_deny_dominates_allow`, and `test_ipv4_mapped_ipv6_cannot_bypass_ipv4_rules`.

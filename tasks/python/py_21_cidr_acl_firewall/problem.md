# Task `py_21_cidr_acl_firewall`: Longest-Prefix-Match CIDR Firewall Policy Engine

## Problem Statement
Implement `CIDRFirewall`, a fail-closed IPv4/IPv6 network policy evaluator.

## Functional Requirements
1. `add_rule(cidr: str, action: str, priority: int = 0) -> None`
   - `action` must be `"ALLOW"` or `"DENY"` (case-insensitive, normalized uppercase); reject other values with `ValueError`.
   - `cidr` must be parsed strictly with `ipaddress.ip_network(cidr, strict=True)` (reject host bits set in network address with `ValueError`).
2. `evaluate(ip_str: str) -> str`
   - Parse `ip_str` using `ipaddress.ip_address`. Reject invalid IP strings with `ValueError`.
   - If `ip_str` is an IPv4-mapped IPv6 address (e.g. `::ffff:10.0.0.5`), normalize to its underlying IPv4 address (`ip.ipv4_mapped`) before matching so IPv4 deny rules cannot be bypassed via IPv6 wrapping.
   - Match only rules of the same IP version whose network contains the normalized IP.
   - Precedence order among matching rules:
     1. **Longest prefix length** (`network.prefixlen` descending — most specific CIDR wins).
     2. **Higher explicit `priority`** (`priority` descending).
     3. **Explicit `"DENY"` dominates `"ALLOW"`** on equal `(prefixlen, priority)`.
   - **Fail-closed default:** If no rule matches, return `"DENY"`.
3. `matched_rule_count(ip_str: str) -> int` returns how many rules match the normalized IP.

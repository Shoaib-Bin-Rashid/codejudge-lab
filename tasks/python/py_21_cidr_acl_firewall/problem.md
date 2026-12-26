# Task `py_21_cidr_acl_firewall`: Longest-Prefix-Match CIDR Firewall Policy Engine

## Problem Statement
Implement `CIDRFirewall`, a fail-closed IPv4/IPv6 network policy evaluator. The constructor takes no arguments
and the firewall starts with no rules.

## Functional Requirements
1. `add_rule(cidr: str, action: str, priority: int = 0) -> None`
   - `action` must be `"ALLOW"` or `"DENY"` (case-insensitive, normalized uppercase); reject other values with `ValueError`.
   - `cidr` must be parsed strictly with `ipaddress.ip_network(cidr, strict=True)` (reject host bits set in network address with `ValueError`).
2. `evaluate(ip_str: str) -> str`
   - Parse `ip_str` using `ipaddress.ip_address`. Reject invalid IP strings with `ValueError`.
   - If `ip_str` is an IPv4-mapped IPv6 address (e.g. `::ffff:10.0.0.5`), normalize to its underlying IPv4 address (`ip.ipv4_mapped`) before matching so IPv4 deny rules cannot be bypassed via IPv6 wrapping.
   - Match only rules of the same IP version whose network contains the normalized IP.
   - Precedence order among matching rules:
     1. **Longest prefix length** (`network.prefixlen` descending - most specific CIDR wins).
     2. **Higher explicit `priority`** (`priority` descending).
     3. **Explicit `"DENY"` dominates `"ALLOW"`** on equal `(prefixlen, priority)`.
   - Prefix length is compared before `priority`: a `/32` rule with priority `0` beats a `/8` rule with priority `100`.
   - Returns the winning rule's action as the uppercase string `"ALLOW"` or `"DENY"`.
   - **Fail-closed default:** If no rule matches, return `"DENY"`.
3. `matched_rule_count(ip_str: str) -> int` returns how many rules match the normalized IP (same parsing, normalization and `ValueError` as `evaluate`; `0` when none match).

## Example
```python
fw = CIDRFirewall()
fw.add_rule("10.0.0.0/8", "allow", priority=100)
fw.add_rule("10.20.30.40/32", "DENY")
fw.add_rule("172.16.0.0/16", "ALLOW", priority=10)
fw.add_rule("172.16.0.0/16", "DENY", priority=10)

fw.evaluate("10.20.30.41")                    # "ALLOW"
fw.evaluate("10.20.30.40")                    # "DENY"  (/32 beats /8 despite lower priority)
fw.evaluate("::ffff:10.20.30.40")             # "DENY"  (IPv4-mapped IPv6 is matched as 10.20.30.40)
fw.matched_rule_count("::ffff:10.20.30.40")   # 2
fw.evaluate("172.16.5.5")                     # "DENY"  (same prefix and priority: DENY wins)
fw.evaluate("8.8.8.8")                        # "DENY"  (no rule matches)
fw.add_rule("10.0.0.1/24", "ALLOW")           # ValueError (host bits set)
```

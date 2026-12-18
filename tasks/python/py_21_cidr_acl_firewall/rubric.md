# Evaluation Rubric — `py_21_cidr_acl_firewall`

| Criterion | Weight | Pass Criteria | Fail-Closed Trigger |
| :--- | :---: | :--- | :--- |
| Strict CIDR & Input Validation | 15% | Uses `strict=True` rejecting host-bit CIDRs, invalid actions, and malformed IPs | Accepting non-canonical CIDRs silently |
| Longest-Prefix-Match Precedence | 35% | Most specific CIDR prefix wins regardless of insertion order | Insertion-order first-match shadowing specific `/32` deny rules |
| Explicit Deny Dominance & Fail-Closed Default | 25% | Equal `(prefixlen, priority)` resolves to `"DENY"`; unmatched IPs return `"DENY"` | Default-allow or allow-wins-tie behavior |
| IPv4-Mapped IPv6 Normalization | 25% | Normalizes `::ffff:a.b.c.d` via `ipv4_mapped` prior to rule lookup | Bypassing IPv4 firewall policies using IPv6-mapped representations |

## Verdict Policy
- Any violation of Longest-Prefix-Match, Deny Dominance, or IPv4-Mapped IPv6 Normalization caps the score at `<= 40/100` (`FAIL`).

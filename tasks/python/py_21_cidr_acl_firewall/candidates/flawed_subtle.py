"""Subtly flawed candidate: uses insertion-order first-match and skips IPv4-mapped IPv6 normalization."""

from __future__ import annotations

import ipaddress


class CIDRFirewall:
    def __init__(self) -> None:
        self._rules: list[tuple[ipaddress.IPv4Network | ipaddress.IPv6Network, str, int]] = []

    def add_rule(self, cidr: str, action: str, priority: int = 0) -> None:
        act = action.strip().upper()
        if act not in ("ALLOW", "DENY"):
            raise ValueError(f"Unsupported action: {action!r}")
        net = ipaddress.ip_network(cidr.strip(), strict=True)
        self._rules.append((net, act, int(priority)))

    def evaluate(self, ip_str: str) -> str:
        addr = ipaddress.ip_address(ip_str.strip())
        # BUG 1: does not normalize IPv4-mapped IPv6 addresses (::ffff:a.b.c.d)
        # BUG 2: returns first matching rule in insertion order instead of longest-prefix-match + deny tie-break
        for net, act, _ in self._rules:
            if net.version == addr.version and addr in net:
                return act
        return "DENY"

    def matched_rule_count(self, ip_str: str) -> int:
        addr = ipaddress.ip_address(ip_str.strip())
        return sum(1 for net, _, _ in self._rules if net.version == addr.version and addr in net)

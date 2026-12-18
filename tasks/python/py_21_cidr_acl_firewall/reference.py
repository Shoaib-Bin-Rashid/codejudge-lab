"""Reference implementation for py_21_cidr_acl_firewall."""

from __future__ import annotations

import ipaddress
from dataclasses import dataclass

IPNetwork = ipaddress.IPv4Network | ipaddress.IPv6Network
IPAddress = ipaddress.IPv4Address | ipaddress.IPv6Address


@dataclass(frozen=True)
class _Rule:
    network: IPNetwork
    action: str
    priority: int


def _normalize_ip(ip_str: str) -> IPAddress:
    addr = ipaddress.ip_address(ip_str.strip())
    if isinstance(addr, ipaddress.IPv6Address) and addr.ipv4_mapped is not None:
        return addr.ipv4_mapped
    return addr


class CIDRFirewall:
    def __init__(self) -> None:
        self._rules: list[_Rule] = []

    def add_rule(self, cidr: str, action: str, priority: int = 0) -> None:
        act = action.strip().upper()
        if act not in ("ALLOW", "DENY"):
            raise ValueError(f"Unsupported action: {action!r}")
        net = ipaddress.ip_network(cidr.strip(), strict=True)
        self._rules.append(_Rule(network=net, action=act, priority=int(priority)))

    def _matching(self, ip_str: str) -> list[_Rule]:
        addr = _normalize_ip(ip_str)
        return [
            r
            for r in self._rules
            if r.network.version == addr.version and addr in r.network
        ]

    def evaluate(self, ip_str: str) -> str:
        matches = self._matching(ip_str)
        if not matches:
            return "DENY"
        # Highest prefixlen, highest priority, DENY (1) over ALLOW (0)
        best = max(
            matches,
            key=lambda r: (r.network.prefixlen, r.priority, 1 if r.action == "DENY" else 0),
        )
        return best.action

    def matched_rule_count(self, ip_str: str) -> int:
        return len(self._matching(ip_str))

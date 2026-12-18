"""Valid alternative implementation using sorted version-partitioned rule tables."""

from __future__ import annotations

import ipaddress


class CIDRFirewall:
    def __init__(self) -> None:
        self._v4: list[tuple[int, int, int, ipaddress.IPv4Network, str]] = []
        self._v6: list[tuple[int, int, int, ipaddress.IPv6Network, str]] = []

    def add_rule(self, cidr: str, action: str, priority: int = 0) -> None:
        norm_action = action.strip().upper()
        if norm_action not in {"ALLOW", "DENY"}:
            raise ValueError("action must be ALLOW or DENY")
        net = ipaddress.ip_network(cidr.strip(), strict=True)
        deny_rank = 1 if norm_action == "DENY" else 0
        entry = (net.prefixlen, int(priority), deny_rank, net, norm_action)
        if isinstance(net, ipaddress.IPv4Network):
            self._v4.append(entry)
            self._v4.sort(key=lambda item: (item[0], item[1], item[2]), reverse=True)
        else:
            self._v6.append(entry)
            self._v6.sort(key=lambda item: (item[0], item[1], item[2]), reverse=True)

    @staticmethod
    def _parse(ip_str: str) -> ipaddress.IPv4Address | ipaddress.IPv6Address:
        ip = ipaddress.ip_address(ip_str.strip())
        if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped is not None:
            return ip.ipv4_mapped
        return ip

    def evaluate(self, ip_str: str) -> str:
        ip = self._parse(ip_str)
        table = self._v4 if isinstance(ip, ipaddress.IPv4Address) else self._v6
        for _, _, _, net, act in table:
            if ip in net:
                return act
        return "DENY"

    def matched_rule_count(self, ip_str: str) -> int:
        ip = self._parse(ip_str)
        table = self._v4 if isinstance(ip, ipaddress.IPv4Address) else self._v6
        return sum(1 for _, _, _, net, _ in table if ip in net)

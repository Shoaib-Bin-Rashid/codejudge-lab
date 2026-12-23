import ipaddress
def ip_in_cidrs(ip: str, cidrs: list[str]) -> bool:
    try: addr = ipaddress.IPv4Address(ip)
    except ValueError: return False
    return any(addr in ipaddress.IPv4Network(c, strict=False) for c in cidrs)

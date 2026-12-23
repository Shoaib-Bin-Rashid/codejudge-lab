import ipaddress
def ip_in_cidrs(ip: str, cidrs: list[str]) -> bool:
    try: addr = int(ipaddress.IPv4Address(ip))
    except ValueError: return False
    for c in cidrs:
        net = ipaddress.IPv4Network(c, strict=False)
        if int(net.network_address) <= addr <= int(net.broadcast_address): return True
    return False

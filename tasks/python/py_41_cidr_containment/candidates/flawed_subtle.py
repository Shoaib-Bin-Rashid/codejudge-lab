def ip_in_cidrs(ip: str, cidrs: list[str]) -> bool:
    return any(ip.startswith(c.split('/')[0].rsplit('.', 1)[0]) for c in cidrs)  # BUG: prefix string match!

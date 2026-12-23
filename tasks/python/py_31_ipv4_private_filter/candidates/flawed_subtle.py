def is_public_ipv4(ip: str) -> bool:
    return not ip.startswith(('10.', '127.', '192.168.'))  # BUG: allows 172.16/12 & 169.254/16!

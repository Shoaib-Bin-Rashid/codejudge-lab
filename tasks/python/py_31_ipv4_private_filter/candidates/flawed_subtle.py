def is_public_ipv4(ip: str) -> bool:
    return not ip.startswith(('10.', '127.', '192.168.'))

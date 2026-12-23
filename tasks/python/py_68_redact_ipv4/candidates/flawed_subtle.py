def mask_ipv4_logs(line: str) -> str:
    return line.replace('192.168.1.5', '192.168.1.xxx')  # BUG: hardcoded IP!

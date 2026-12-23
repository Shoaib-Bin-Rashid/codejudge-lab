import re
def mask_ipv4_logs(line: str) -> str:
    return re.sub(r'\b(\d{1,3}\.\d{1,3}\.\d{1,3})\.\d{1,3}\b', lambda m: m.group(1) + '.xxx', line)

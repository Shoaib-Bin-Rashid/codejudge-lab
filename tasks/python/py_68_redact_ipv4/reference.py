import re
_IP = re.compile(r'\b(\d{1,3}\.\d{1,3}\.\d{1,3})\.\d{1,3}\b')
def mask_ipv4_logs(line: str) -> str:
    return _IP.sub(r'\1.xxx', line)

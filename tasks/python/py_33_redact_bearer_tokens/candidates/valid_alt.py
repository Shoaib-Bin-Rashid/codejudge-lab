import re
def redact_auth(text: str) -> str:
    return re.sub(r'(?i)(authorization\s*:\s*bearer\s+)\S+', lambda m: m.group(1) + '[REDACTED]', text)

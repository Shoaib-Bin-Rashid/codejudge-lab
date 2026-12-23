import re
_P = re.compile(r'(?i)(authorization\s*:\s*bearer\s+)([^\s,;]+)')
def redact_auth(text: str) -> str:
    return _P.sub(r'\1[REDACTED]', text)

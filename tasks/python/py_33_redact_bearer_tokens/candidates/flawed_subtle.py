def redact_auth(text: str) -> str:
    return text.replace('Authorization: Bearer secret', 'Authorization: Bearer [REDACTED]')  # BUG: case-sensitive literal!

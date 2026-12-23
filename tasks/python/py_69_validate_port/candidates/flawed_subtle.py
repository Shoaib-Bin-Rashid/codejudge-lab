def validate_port(raw: object) -> int:
    p = int(raw)  # BUG: accepts bool True->1 & port 0/99999!
    return p

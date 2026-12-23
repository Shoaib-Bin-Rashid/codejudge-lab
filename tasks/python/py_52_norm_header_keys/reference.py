def get_header(headers: dict[str, str], name: str) -> str | None:
    target = name.strip().lower()
    for k, v in headers.items():
        if k.strip().lower() == target: return v
    return None

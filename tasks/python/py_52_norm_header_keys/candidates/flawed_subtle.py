def get_header(headers: dict[str, str], name: str) -> str | None:
    return headers.get(name)  # BUG: case-sensitive!

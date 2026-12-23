def get_header(headers: dict[str, str], name: str) -> str | None:
    norm = {k.strip().lower(): v for k, v in headers.items()}
    return norm.get(name.strip().lower())

def parse_env(text: str) -> dict[str, str]:
    return dict(line.split('=', 1) for line in text.splitlines() if '=' in line and not line.startswith('#'))  # BUG: keeps quotes & ignores bad lines!

def safe_filename(name: str) -> str:
    return name.replace(' ', '_')  # BUG: allows ../ and slashes!

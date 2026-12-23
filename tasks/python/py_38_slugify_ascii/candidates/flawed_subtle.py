def slugify(text: str) -> str:
    return text.lower().replace(' ', '-')  # BUG: leaves punctuation & double dashes!

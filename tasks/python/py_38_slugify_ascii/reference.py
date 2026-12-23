import re, unicodedata
def slugify(text: str) -> str:
    norm = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode('ascii').lower()
    return re.sub(r'[^a-z0-9]+', '-', norm).strip('-')

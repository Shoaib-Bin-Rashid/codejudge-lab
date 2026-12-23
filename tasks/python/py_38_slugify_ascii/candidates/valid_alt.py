import re, unicodedata
def slugify(text: str) -> str:
    s = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode('ascii').lower()
    parts = [p for p in re.split(r'[^a-z0-9]+', s) if p]
    return '-'.join(parts)

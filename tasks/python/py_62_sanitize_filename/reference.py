import re
def safe_filename(name: str) -> str:
    base = name.replace('\\', '/').split('/')[-1].strip()
    cleaned = re.sub(r'[^A-Za-z0-9._-]+', '_', base).strip('._')
    if not cleaned or cleaned in ('.', '..'): raise ValueError('unsafe name')
    return cleaned[:128]

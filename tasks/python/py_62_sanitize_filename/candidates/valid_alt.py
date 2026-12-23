import os, re
def safe_filename(name: str) -> str:
    leaf = os.path.basename(name.replace('\\', '/')).strip()
    safe = ''.join(c if (c.isalnum() or c in '._-') else '_' for c in leaf).strip('._')
    safe = re.sub(r'_+', '_', safe)
    if not safe: raise ValueError('empty')
    return safe[:128]

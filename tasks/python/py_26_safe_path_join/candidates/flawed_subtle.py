import os
def safe_join(base: str, rel: str) -> str:
    if os.path.isabs(rel):
        raise ValueError("abs")
    return os.path.normpath(os.path.join(base, rel))  # BUG: allows ../ escape!

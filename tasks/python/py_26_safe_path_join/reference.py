from pathlib import Path
def safe_join(base: str, rel: str) -> str:
    if not rel or Path(rel).is_absolute() or "\x00" in rel:
        raise ValueError("unsafe path")
    root = Path(base).resolve()
    target = (root / rel).resolve()
    target.relative_to(root)
    return str(target)

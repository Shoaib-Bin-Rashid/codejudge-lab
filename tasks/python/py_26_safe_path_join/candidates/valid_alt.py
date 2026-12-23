import os
def safe_join(base: str, rel: str) -> str:
    if not rel or os.path.isabs(rel) or "\x00" in rel:
        raise ValueError("unsafe path")
    root = os.path.realpath(base)
    target = os.path.realpath(os.path.join(root, rel))
    if os.path.commonpath([root, target]) != root:
        raise ValueError("traversal")
    return target

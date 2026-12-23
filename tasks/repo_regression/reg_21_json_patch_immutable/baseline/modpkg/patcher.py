def apply_set(doc: dict, key: str, val: object) -> dict:
    doc[key] = val  # BUG: mutates caller dict in place!
    return doc

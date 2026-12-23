def dedupe_by(items, key_fn=lambda x: x):
    table = {}
    for item in items:
        k = key_fn(item)
        if k not in table:
            table[k] = item
    return list(table.values())

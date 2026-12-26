def dedupe_by(items, key_fn=lambda x: x):
    return list({key_fn(x): x for x in items}.values())

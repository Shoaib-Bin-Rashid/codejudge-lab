def cached_get(store: dict, k: str, loader):
    val = store.get(k)
    if val:
        return val
    val = loader(k)
    store[k] = val
    return val  # BUG: treats 0/False/None as cache miss!

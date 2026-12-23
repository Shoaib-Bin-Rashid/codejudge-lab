def rotate_session(store: dict, sid: str) -> str:
    user = store.get(sid)
    if not user: raise ValueError('invalid')
    new_sid = sid + '_next'
    store[new_sid] = user
    return new_sid  # BUG: fails to revoke old sid

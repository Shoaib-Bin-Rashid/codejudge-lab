from datetime import datetime, timezone
def parse_utc(ts: str) -> datetime:
    if not isinstance(ts, str) or len(ts) < 20:
        raise ValueError("invalid timestamp")
    if ts.endswith(("Z", "z")):
        dt = datetime.fromisoformat(ts[:-1]).replace(tzinfo=timezone.utc)
        return dt
    dt = datetime.fromisoformat(ts)
    if dt.tzinfo is None or dt.utcoffset() is None:
        raise ValueError("missing offset")
    return dt.astimezone(timezone.utc)

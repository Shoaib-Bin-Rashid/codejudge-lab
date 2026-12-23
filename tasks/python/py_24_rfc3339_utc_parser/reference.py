from datetime import datetime, timezone
def parse_utc(ts: str) -> datetime:
    if not isinstance(ts, str) or ("T" not in ts and "t" not in ts):
        raise ValueError("invalid RFC 3339 timestamp")
    norm = ts[:-1] + "+00:00" if ts.endswith(("Z", "z")) else ts
    dt = datetime.fromisoformat(norm)
    if dt.tzinfo is None:
        raise ValueError("timezone offset required")
    return dt.astimezone(timezone.utc)

from __future__ import annotations

import csv
import io


def _neutralize(val: object) -> str:
    if val is None:
        return ""
    if type(val) in (int, float):
        return str(val)
    s = str(val)
    if not s:
        return s
    stripped = s.lstrip(" \t\r\n")
    if s[0] in "=+-@\t\r" or (stripped and stripped[0] in "=+-@"):
        return "'" + s
    return s


def serialize_safe_csv(headers: list[str], rows: list[list[object]]) -> str:
    if not headers:
        return ""
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\r\n", quoting=csv.QUOTE_MINIMAL)
    writer.writerow([_neutralize(h) for h in headers])
    for r in rows:
        if len(r) != len(headers):
            raise ValueError("Mismatched column count")
        writer.writerow([_neutralize(c) for c in r])
    return buf.getvalue()

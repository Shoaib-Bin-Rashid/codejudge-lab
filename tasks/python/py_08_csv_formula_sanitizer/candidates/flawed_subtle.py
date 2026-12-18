from __future__ import annotations


def _format(val: object) -> str:
    if val is None:
        return ""
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        return str(val)
    s = str(val)
    # Subtle security bug 1: only checks s[0], bypassed by leading whitespace "   =HYPERLINK(...)"
    # Subtle bug 2: forgets to escape embedded quotes as "" when wrapping in quotes
    if s and s[0] in ("=", "+", "-", "@"):
        s = "'" + s
    if "," in s or "\n" in s:
        s = '"' + s + '"'
    return s


def serialize_safe_csv(headers: list[str], rows: list[list[object]]) -> str:
    if not headers:
        return ""
    lines = [",".join(_format(h) for h in headers)]
    for row in rows:
        if len(row) != len(headers):
            raise ValueError("bad row length")
        lines.append(",".join(_format(c) for c in row))
    return "\r\n".join(lines) + "\r\n"

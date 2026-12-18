from __future__ import annotations

_DIRECT_TRIGGERS = ("=", "+", "-", "@", "\t", "\r")
_STRIPPED_TRIGGERS = ("=", "+", "-", "@")


def _format_cell(val: object) -> str:
    if val is None:
        text = ""
    elif isinstance(val, (int, float)) and not isinstance(val, bool):
        text = str(val)
    else:
        text = str(val)
        if text and (text[0] in _DIRECT_TRIGGERS or text.lstrip(" \t\r\n").startswith(_STRIPPED_TRIGGERS)):
            text = "'" + text

    if any(ch in text for ch in (",", '"', "\r", "\n")):
        text = '"' + text.replace('"', '""') + '"'
    return text


def serialize_safe_csv(headers: list[str], rows: list[list[object]]) -> str:
    if not headers:
        return ""
    ncols = len(headers)
    lines = [",".join(_format_cell(h) for h in headers)]
    for row in rows:
        if len(row) != ncols:
            raise ValueError(f"Row length {len(row)} does not match header count {ncols}")
        lines.append(",".join(_format_cell(cell) for cell in row))
    return "\r\n".join(lines) + "\r\n"

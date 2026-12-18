from __future__ import annotations

import json


class NDJSONFramer:
    def __init__(self, max_line_bytes: int = 65536) -> None:
        if max_line_bytes <= 0:
            raise ValueError("bad max")
        self._max = max_line_bytes
        self._text_buf = ""

    def feed(self, chunk: bytes) -> list[object]:
        # Subtle streaming bug 1: decodes each TCP chunk independently as UTF-8 -> crashes when a multi-byte character splits across chunks!
        # Subtle bug 2: only checks length after '\n' arrives, failing to reject oversized unterminated chunks immediately!
        self._text_buf += chunk.decode("utf-8")
        out = []
        while "\n" in self._text_buf:
            line, self._text_buf = self._text_buf.split("\n", 1)
            line = line.strip()
            if not line:
                continue
            if len(line.encode("utf-8")) > self._max:
                raise ValueError("too long")
            out.append(json.loads(line))
        return out

    def finish(self) -> list[object]:
        line = self._text_buf.strip()
        self._text_buf = ""
        return [json.loads(line)] if line else []

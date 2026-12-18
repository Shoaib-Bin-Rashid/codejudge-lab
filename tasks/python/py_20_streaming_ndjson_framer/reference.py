from __future__ import annotations

import json


class NDJSONFramer:
    def __init__(self, max_line_bytes: int = 65536) -> None:
        if max_line_bytes <= 0:
            raise ValueError("max_line_bytes must be > 0")
        self._max = max_line_bytes
        self._buf = bytearray()

    def _parse_line(self, raw_line: bytes) -> object | None:
        if raw_line.endswith(b"\r"):
            raw_line = raw_line[:-1]
        if len(raw_line) > self._max:
            raise ValueError("line exceeds max_line_bytes")
        if not raw_line.strip():
            return None
        try:
            text = raw_line.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise ValueError("invalid UTF-8") from exc
        try:
            return json.loads(text)
        except json.JSONDecodeError as exc:
            raise ValueError("invalid JSON") from exc

    def feed(self, chunk: bytes) -> list[object]:
        out: list[object] = []
        self._buf.extend(chunk)
        while True:
            nl = self._buf.find(b"\n")
            if nl == -1:
                effective_len = len(self._buf) - (1 if self._buf.endswith(b"\r") else 0)
                if effective_len > self._max:
                    self._buf.clear()
                    raise ValueError("line exceeds max_line_bytes")
                break
            line = bytes(self._buf[:nl])
            del self._buf[: nl + 1]
            parsed = self._parse_line(line)
            if parsed is not None:
                out.append(parsed)
        return out

    def finish(self) -> list[object]:
        if not self._buf:
            return []
        tail = bytes(self._buf)
        self._buf.clear()
        parsed = self._parse_line(tail)
        return [parsed] if parsed is not None else []

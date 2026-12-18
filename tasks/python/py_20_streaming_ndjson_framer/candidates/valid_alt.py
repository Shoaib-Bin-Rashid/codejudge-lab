from __future__ import annotations

import json


class NDJSONFramer:
    def __init__(self, max_line_bytes: int = 65536) -> None:
        if max_line_bytes <= 0:
            raise ValueError("max_line_bytes must be positive")
        self.max_line_bytes = max_line_bytes
        self._pending = b""

    def _decode_record(self, raw: bytes) -> tuple[bool, object]:
        trimmed = raw[:-1] if raw.endswith(b"\r") else raw
        if len(trimmed) > self.max_line_bytes:
            raise ValueError("line exceeds max_line_bytes")
        if trimmed.strip() == b"":
            return False, None
        try:
            return True, json.loads(trimmed.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError(str(exc)) from exc

    def feed(self, chunk: bytes) -> list[object]:
        data = self._pending + chunk
        parts = data.split(b"\n")
        complete, remainder = parts[:-1], parts[-1]
        records: list[object] = []
        for raw_line in complete:
            ok, obj = self._decode_record(raw_line)
            if ok:
                records.append(obj)
        rem_len = len(remainder) - (1 if remainder.endswith(b"\r") else 0)
        if rem_len > self.max_line_bytes:
            self._pending = b""
            raise ValueError("line exceeds max_line_bytes")
        self._pending = remainder
        return records

    def finish(self) -> list[object]:
        rem = self._pending
        self._pending = b""
        if not rem:
            return []
        ok, obj = self._decode_record(rem)
        return [obj] if ok else []

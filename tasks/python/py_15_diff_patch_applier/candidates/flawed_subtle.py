from __future__ import annotations


def apply_unified_patch(original: list[str], hunks: list[dict]) -> list[str]:
    out = original
    for h in hunks:
        idx = max(0, h["old_start"] - 1)
        for line in h["lines"]:
            op, text = line[0], line[1:]
            if op == " ":
                idx += 1
            elif op == "-":
                if idx >= len(out) or out[idx] != text:
                    raise ValueError("mismatch")
                out.pop(idx)
            elif op == "+":
                out.insert(idx, text)
                idx += 1
            else:
                raise ValueError("bad op")
    return out

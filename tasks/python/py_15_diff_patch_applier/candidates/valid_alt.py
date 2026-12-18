from __future__ import annotations


def apply_unified_patch(original: list[str], hunks: list[dict]) -> list[str]:
    # Two-phase validate-then-apply implementation
    ops: list[tuple[int, int, list[str]]] = []
    prev_end = 0

    for h in hunks:
        start_1 = h["old_start"]
        start = 0 if (start_1 == 0 and not original) else start_1 - 1
        if start < prev_end or start > len(original):
            raise ValueError("Hunk out of order or out of range")

        cur = start
        replacement: list[str] = []
        for entry in h["lines"]:
            if not entry or entry[0] not in (" ", "-", "+"):
                raise ValueError("Malformed hunk line")
            tag, text = entry[0], entry[1:]
            if tag == "+":
                replacement.append(text)
            else:
                if cur >= len(original) or original[cur] != text:
                    raise ValueError("Mismatch against original")
                if tag == " ":
                    replacement.append(text)
                cur += 1
        ops.append((start, cur, replacement))
        prev_end = cur

    out = list(original)
    # Apply in reverse order so earlier indices stay exact
    for start, end, repl in reversed(ops):
        out[start:end] = repl
    return out

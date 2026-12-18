from __future__ import annotations


def apply_unified_patch(original: list[str], hunks: list[dict]) -> list[str]:
    result: list[str] = []
    orig_idx = 0  # 0-based cursor in original

    for hunk in hunks:
        old_start = hunk["old_start"]
        lines = hunk["lines"]
        target_idx = 0 if (old_start == 0 and len(original) == 0) else old_start - 1

        if target_idx < orig_idx or target_idx > len(original):
            raise ValueError(f"Invalid or overlapping hunk old_start={old_start}")

        # Copy untouched lines before this hunk
        result.extend(original[orig_idx:target_idx])
        orig_idx = target_idx

        for raw in lines:
            if not raw or raw[0] not in (" ", "-", "+"):
                raise ValueError(f"Invalid hunk line prefix: {raw!r}")
            op, content = raw[0], raw[1:]
            if op == " ":
                if orig_idx >= len(original) or original[orig_idx] != content:
                    raise ValueError(f"Context mismatch at line {orig_idx + 1}")
                result.append(content)
                orig_idx += 1
            elif op == "-":
                if orig_idx >= len(original) or original[orig_idx] != content:
                    raise ValueError(f"Deletion mismatch at line {orig_idx + 1}")
                orig_idx += 1
            else:
                result.append(content)

    result.extend(original[orig_idx:])
    return result

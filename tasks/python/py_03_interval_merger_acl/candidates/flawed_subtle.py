from __future__ import annotations


def resolve_allowed_ports(rules: list[tuple[str, int, int]]) -> list[tuple[int, int]]:
    # Subtle bugs:
    # 1. Uses `< pe` instead of `<= pe + 1` when merging, failing to merge adjacent ranges like (80,80)+(81,82)
    # 2. Subtracts only overlapping denies where d_s >= a_s, failing when a deny starts before a_s and cuts the left side
    allows = []
    denies = []
    for action, start, end in rules:
        if action not in {"ALLOW", "DENY"} or not (0 <= start <= end <= 65535):
            raise ValueError("invalid")
        (allows if action == "ALLOW" else denies).append((start, end))

    if not allows:
        return []
    allows.sort()
    merged = [allows[0]]
    for s, e in allows[1:]:
        ps, pe = merged[-1]
        if s <= pe:  # misses adjacent s == pe + 1
            merged[-1] = (ps, max(pe, e))
        else:
            merged.append((s, e))

    for d_s, d_e in sorted(denies):
        nxt = []
        for a_s, a_e in merged:
            if d_e < a_s or d_s > a_e:
                nxt.append((a_s, a_e))
            elif d_s <= a_s and d_e >= a_e:
                continue
            elif d_s > a_s and d_e < a_e:
                nxt.append((a_s, d_s - 1))
                nxt.append((d_e + 1, a_e))
            elif d_s > a_s:
                nxt.append((a_s, d_s - 1))
            else:
                # Off-by-one bug: forgets +1, leaving denied port d_e still allowed!
                nxt.append((d_e, a_e))
        merged = nxt
    return merged

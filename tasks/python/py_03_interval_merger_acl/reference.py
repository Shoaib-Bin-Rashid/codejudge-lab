from __future__ import annotations


def _merge(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not intervals:
        return []
    intervals = sorted(intervals)
    merged = [intervals[0]]
    for s, e in intervals[1:]:
        ps, pe = merged[-1]
        if s <= pe + 1:
            merged[-1] = (ps, max(pe, e))
        else:
            merged.append((s, e))
    return merged


def resolve_allowed_ports(rules: list[tuple[str, int, int]]) -> list[tuple[int, int]]:
    allows: list[tuple[int, int]] = []
    denies: list[tuple[int, int]] = []
    for action, start, end in rules:
        if action not in {"ALLOW", "DENY"}:
            raise ValueError(f"Invalid action: {action!r}")
        if not (0 <= start <= end <= 65535):
            raise ValueError(f"Invalid port range: ({start}, {end})")
        if action == "ALLOW":
            allows.append((start, end))
        else:
            denies.append((start, end))

    allowed = _merge(allows)
    denied = _merge(denies)
    if not allowed or not denied:
        return allowed

    result: list[tuple[int, int]] = []
    j = 0
    for a_s, a_e in allowed:
        cur_s = a_s
        while j < len(denied) and denied[j][1] < cur_s:
            j += 1
        k = j
        while k < len(denied) and denied[k][0] <= a_e:
            d_s, d_e = denied[k]
            if d_s > cur_s:
                result.append((cur_s, d_s - 1))
            cur_s = max(cur_s, d_e + 1)
            if cur_s > a_e:
                break
            k += 1
        if cur_s <= a_e:
            result.append((cur_s, a_e))
    return result

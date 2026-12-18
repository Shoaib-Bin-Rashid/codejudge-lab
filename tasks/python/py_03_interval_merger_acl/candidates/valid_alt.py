from __future__ import annotations


def resolve_allowed_ports(rules: list[tuple[str, int, int]]) -> list[tuple[int, int]]:
    # Coordinate-compression sweep-line implementation
    events_allow: list[tuple[int, int]] = []
    events_deny: list[tuple[int, int]] = []
    coords: set[int] = set()

    for action, start, end in rules:
        if action not in {"ALLOW", "DENY"}:
            raise ValueError("Invalid action")
        if not (0 <= start <= end <= 65535):
            raise ValueError("Invalid range")
        # half-open [start, end + 1)
        coords.add(start)
        coords.add(end + 1)
        if action == "ALLOW":
            events_allow.append((start, end + 1))
        else:
            events_deny.append((start, end + 1))

    if not events_allow:
        return []

    pts = sorted(coords)
    idx = {v: i for i, v in enumerate(pts)}
    diff_allow = [0] * len(pts)
    diff_deny = [0] * len(pts)

    for s, e in events_allow:
        diff_allow[idx[s]] += 1
        diff_allow[idx[e]] -= 1
    for s, e in events_deny:
        diff_deny[idx[s]] += 1
        diff_deny[idx[e]] -= 1

    out: list[tuple[int, int]] = []
    a_cnt = 0
    d_cnt = 0
    for i in range(len(pts) - 1):
        a_cnt += diff_allow[i]
        d_cnt += diff_deny[i]
        if a_cnt > 0 and d_cnt == 0:
            seg_s, seg_e = pts[i], pts[i + 1] - 1
            if out and out[-1][1] + 1 == seg_s:
                out[-1] = (out[-1][0], seg_e)
            else:
                out.append((seg_s, seg_e))
    return out

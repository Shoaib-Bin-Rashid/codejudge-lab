from __future__ import annotations

from datetime import datetime, timedelta


def _parse(spec: str, lo: int, hi: int) -> set[int]:
    vals = set()
    for p in spec.split(","):
        step = 1
        if "/" in p:
            p, s = p.split("/", 1)
            step = int(s)
        if p == "*":
            a, b = lo, hi
        elif "-" in p:
            a, b = map(int, p.split("-", 1))
        else:
            a = b = int(p)
        if a < lo or b > hi or a > b:
            raise ValueError("oob")
        for x in range(a, b + 1, step):
            vals.add(0 if (hi == 7 and x == 7) else x)
    return vals


def next_cron_trigger(expr: str, after: datetime) -> datetime:
    parts = expr.split()
    if len(parts) != 5:
        raise ValueError("5 fields")
    mins = _parse(parts[0], 0, 59)
    hrs = _parse(parts[1], 0, 23)
    doms = _parse(parts[2], 1, 31)
    mons = _parse(parts[3], 1, 12)
    dows = _parse(parts[4], 0, 7)

    # Subtle bugs:
    # 1. Uses AND instead of Vixie Cron OR when both DOM and DOW are restricted!
    # 2. Only searches 366 days ahead -> fails on leap-year Feb 29 (2025 -> 2028)!
    cur = after.replace(second=0, microsecond=0) + timedelta(minutes=1)
    end = cur + timedelta(days=366)
    while cur <= end:
        cdow = (cur.weekday() + 1) % 7
        if cur.month in mons and cur.day in doms and cdow in dows and cur.hour in hrs and cur.minute in mins:
            return cur
        cur += timedelta(minutes=1)
    raise ValueError("not found")

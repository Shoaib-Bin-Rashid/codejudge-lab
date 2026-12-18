from __future__ import annotations

import calendar
from datetime import datetime, timedelta


def _expand(spec: str, mn: int, mx: int, wrap7: bool = False) -> set[int]:
    out: set[int] = set()
    for seg in spec.split(","):
        if "/" in seg:
            lhs, rhs = seg.split("/", 1)
            if not rhs.isdigit() or int(rhs) < 1:
                raise ValueError("bad step")
            step = int(rhs)
        else:
            lhs, step = seg, 1
        if lhs == "*":
            a, b = mn, mx
        elif "-" in lhs:
            p1, p2 = lhs.split("-", 1)
            if not (p1.isdigit() and p2.isdigit()):
                raise ValueError("bad range")
            a, b = int(p1), int(p2)
        else:
            if not lhs.isdigit():
                raise ValueError("bad num")
            a = int(lhs)
            b = mx if "/" in seg else a
        if a < mn or b > mx or a > b:
            raise ValueError("range oob")
        for x in range(a, b + 1, step):
            out.add(0 if (wrap7 and x == 7) else x)
    return out


def next_cron_trigger(expr: str, after: datetime) -> datetime:
    toks = expr.split()
    if len(toks) != 5:
        raise ValueError("Need 5 fields")
    mins = sorted(_expand(toks[0], 0, 59))
    hrs = sorted(_expand(toks[1], 0, 23))
    doms = _expand(toks[2], 1, 31)
    mons = sorted(_expand(toks[3], 1, 12))
    dows = _expand(toks[4], 0, 7, wrap7=True)

    dom_any = toks[2] == "*"
    dow_any = toks[4] == "*"
    start = after.replace(second=0, microsecond=0) + timedelta(minutes=1)

    for year in range(start.year, start.year + 9):
        for month in mons:
            if year == start.year and month < start.month:
                continue
            ndays = calendar.monthrange(year, month)[1]
            d_lo = start.day if (year == start.year and month == start.month) else 1
            for day in range(d_lo, ndays + 1):
                cdow = (datetime(year, month, day).weekday() + 1) % 7
                if dom_any and dow_any:
                    ok = True
                elif dom_any:
                    ok = cdow in dows
                elif dow_any:
                    ok = day in doms
                else:
                    ok = (day in doms) or (cdow in dows)
                if not ok:
                    continue
                for h in hrs:
                    if (year, month, day) == (start.year, start.month, start.day) and h < start.hour:
                        continue
                    for m in mins:
                        cand = datetime(year, month, day, h, m, tzinfo=after.tzinfo)
                        if cand >= start:
                            return cand
    raise ValueError("No valid cron match")

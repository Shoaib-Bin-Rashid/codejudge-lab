from __future__ import annotations

from datetime import datetime, timedelta


def _parse_field(field: str, lo: int, hi: int, is_dow: bool = False) -> set[int]:
    vals: set[int] = set()
    for part in field.split(","):
        if not part:
            raise ValueError(f"Empty cron token in {field!r}")
        step = 1
        if "/" in part:
            base, step_s = part.split("/", 1)
            if not step_s.isdigit() or int(step_s) <= 0:
                raise ValueError(f"Invalid step: {part!r}")
            step = int(step_s)
        else:
            base = part

        if base == "*":
            start, end = lo, hi
        elif "-" in base:
            a_s, b_s = base.split("-", 1)
            if not (a_s.isdigit() and b_s.isdigit()):
                raise ValueError(f"Invalid range: {part!r}")
            start, end = int(a_s), int(b_s)
        else:
            if not base.isdigit():
                raise ValueError(f"Invalid value: {part!r}")
            start = int(base)
            end = hi if "/" in part else start

        if start < lo or end > hi or start > end:
            raise ValueError(f"Out of bounds: {part!r}")
        for v in range(start, end + 1, step):
            vals.add(0 if (is_dow and v == 7) else v)
    return vals


def next_cron_trigger(expr: str, after: datetime) -> datetime:
    parts = expr.strip().split()
    if len(parts) != 5:
        raise ValueError("Cron expression must have 5 fields")
    f_min, f_hr, f_dom, f_mon, f_dow = parts
    mins = sorted(_parse_field(f_min, 0, 59))
    hrs = sorted(_parse_field(f_hr, 0, 23))
    doms = _parse_field(f_dom, 1, 31)
    mons = _parse_field(f_mon, 1, 12)
    dows = _parse_field(f_dow, 0, 7, is_dow=True)

    dom_star = f_dom == "*"
    dow_star = f_dow == "*"

    # Quick check for impossible DOM+Month (e.g., Feb 30/31, Apr 31) when DOW is *
    max_days = {1: 31, 2: 29, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
    if dow_star and not any(d <= max_days[m] for m in mons for d in doms):
        raise ValueError("Impossible day/month combination")

    cur = after.replace(second=0, microsecond=0) + timedelta(minutes=1)
    limit_year = after.year + 8  # covers leap-year century gaps within standard range

    while cur.year <= limit_year:
        if cur.month not in mons:
            # jump to first day of next month
            if cur.month == 12:
                cur = cur.replace(year=cur.year + 1, month=1, day=1, hour=0, minute=0)
            else:
                cur = cur.replace(month=cur.month + 1, day=1, hour=0, minute=0)
            continue

        # Convert Python weekday (Mon=0..Sun=6) to Cron DOW (Sun=0..Sat=6)
        cron_dow = (cur.weekday() + 1) % 7
        dom_ok = cur.day in doms
        dow_ok = cron_dow in dows
        if dom_star and dow_star:
            day_match = True
        elif dom_star:
            day_match = dow_ok
        elif dow_star:
            day_match = dom_ok
        else:
            day_match = dom_ok or dow_ok

        if not day_match:
            cur = (cur + timedelta(days=1)).replace(hour=0, minute=0)
            continue

        if cur.hour not in hrs:
            nxt_hrs = [h for h in hrs if h > cur.hour]
            if nxt_hrs:
                cur = cur.replace(hour=nxt_hrs[0], minute=mins[0])
            else:
                cur = (cur + timedelta(days=1)).replace(hour=0, minute=0)
            continue

        if cur.minute not in mins:
            nxt_mins = [m for m in mins if m > cur.minute]
            if nxt_mins:
                cur = cur.replace(minute=nxt_mins[0])
            else:
                cur = (cur + timedelta(hours=1)).replace(minute=0)
            continue

        return cur

    raise ValueError("No trigger found within search horizon")

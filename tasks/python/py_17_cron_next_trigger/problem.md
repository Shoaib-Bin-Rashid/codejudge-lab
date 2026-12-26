# Task py_17: Cron Expression Next-Trigger Calculator (UTC)

## Problem Statement
Implement `next_cron_trigger(expr: str, after: datetime) -> datetime`:
- `expr` has 5 whitespace-separated fields: `minute hour day_of_month month day_of_week` (where `day_of_week` uses `0=Sunday .. 6=Saturday` and `7=Sunday`).
- Supports `*`, exact integers, comma lists (`1,15`), ranges (`1-5`), and steps (`*/15`, `0-30/10`).
- Allowed values: minute `0-59`, hour `0-23`, day_of_month `1-31`, month `1-12`, day_of_week `0-7`. A value outside its range (e.g. minute `60`), a field count other than 5, or any other malformed field raises `ValueError`.
- Returns the **strictly next** `datetime` after `after` (seconds/microseconds zeroed, starting at least 1 minute after `after`) matching `expr`. A time equal to `after` is never returned, even if it matches.
- The result keeps the `tzinfo` of `after` (a timezone-aware UTC `after` gives a timezone-aware UTC result); no timezone conversion is done.
- **Standard Vixie Cron DOM/DOW Rule:**
  - If BOTH `day_of_month` and `day_of_week` are restricted (neither is `*`), a date matches if **EITHER** DOM matches **OR** DOW matches!
  - If only one is restricted, that field must match.
- Must handle leap-year `Feb 29` (`0 0 29 2 *`) cleanly across non-leap years (e.g., from 2025 -> `2028-02-29 00:00`) and raise `ValueError` on invalid syntax or impossible calendar dates like `0 0 31 2 *`.

## Examples
```python
from datetime import datetime, timezone
utc = timezone.utc

next_cron_trigger("*/15 * * * *", datetime(2026, 6, 1, 10, 7, 42, tzinfo=utc))   # datetime(2026, 6, 1, 10, 15, tzinfo=utc)
next_cron_trigger("30 12 * * *", datetime(2026, 6, 1, 12, 30, tzinfo=utc))       # datetime(2026, 6, 2, 12, 30, tzinfo=utc)
# 2026-06-01 is a Monday: "15th of June OR any Monday in June"
next_cron_trigger("0 9 15 6 1", datetime(2026, 6, 1, 8, 0, tzinfo=utc))          # datetime(2026, 6, 1, 9, 0, tzinfo=utc)
next_cron_trigger("0 9 15 6 1", datetime(2026, 6, 1, 9, 0, tzinfo=utc))          # datetime(2026, 6, 8, 9, 0, tzinfo=utc)
```

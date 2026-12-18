# Task py_17: Cron Expression Next-Trigger Calculator (UTC)

## Problem Statement
Implement `next_cron_trigger(expr: str, after: datetime) -> datetime`:
- `expr` has 5 whitespace-separated fields: `minute hour day_of_month month day_of_week` (where `day_of_week` uses `0=Sunday .. 6=Saturday` and `7=Sunday`).
- Supports `*`, exact integers, comma lists (`1,15`), ranges (`1-5`), and steps (`*/15`, `0-30/10`).
- Returns the **strictly next** `datetime` after `after` (seconds/microseconds zeroed, starting at least 1 minute after `after`) matching `expr`.
- **Standard Vixie Cron DOM/DOW Rule:**
  - If BOTH `day_of_month` and `day_of_week` are restricted (neither is `*`), a date matches if **EITHER** DOM matches **OR** DOW matches!
  - If only one is restricted, that field must match.
- Must handle leap-year `Feb 29` (`0 0 29 2 *`) cleanly across non-leap years (e.g., from 2025 -> `2028-02-29 00:00`) and raise `ValueError` on invalid syntax or impossible calendar dates like `0 0 31 2 *`.

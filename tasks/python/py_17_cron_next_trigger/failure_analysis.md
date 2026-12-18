# Failure Analysis — py_17_cron_next_trigger

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Combines `day in doms` and `dow in dows` with `and` instead of standard Vixie Cron `or` when both are restricted.
2. Caps search at 366 days, failing on leap-year schedules like `0 0 29 2 *` across non-leap years.

## Why Naive Tests Miss It
- Basic step schedules, Sunday-7 checks, month rollovers, and syntax errors all pass (`6/8` tests pass).

## Failing Benchmark Tests
- `test_leap_year_feb_29_across_non_leap_years`
- `test_vixie_dom_dow_or_semantics`

## Engineering Fix
Apply OR semantics whenever neither DOM nor DOW is `*`, and jump by month/day across up to 8 years so leap-year dates resolve instantly.

from datetime import datetime, timezone
import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
next_cron_trigger = mod.next_cron_trigger


def _utc(y: int, mo: int, d: int, h: int, mi: int, s: int = 0) -> datetime:
    return datetime(y, mo, d, h, mi, s, tzinfo=timezone.utc)


def test_every_15_minutes():
    assert next_cron_trigger("*/15 * * * *", _utc(2026, 6, 1, 10, 7)) == _utc(2026, 6, 1, 10, 15)


def test_strictly_after_exact_match():
    assert next_cron_trigger("30 12 * * *", _utc(2026, 6, 1, 12, 30, 0)) == _utc(2026, 6, 2, 12, 30)


def test_leap_year_feb_29_across_non_leap_years():
    assert next_cron_trigger("0 0 29 2 *", _utc(2025, 3, 1, 0, 0)) == _utc(2028, 2, 29, 0, 0)


def test_vixie_dom_dow_or_semantics():
    # 2026-06-01 is Monday (dow=1). Expr: DOM=15 OR DOW=1 (Monday) -> June 1 (Monday) MUST match, not wait for a Monday the 15th!
    res = next_cron_trigger("0 9 15 6 1", _utc(2026, 6, 1, 8, 0))
    assert res == _utc(2026, 6, 1, 9, 0)


def test_sunday_as_7_and_0():
    # 2026-06-07 is Sunday
    assert next_cron_trigger("0 8 * * 7", _utc(2026, 6, 6, 12, 0)) == _utc(2026, 6, 7, 8, 0)
    assert next_cron_trigger("0 8 * * 0", _utc(2026, 6, 6, 12, 0)) == _utc(2026, 6, 7, 8, 0)


def test_month_rollover_december_to_january():
    assert next_cron_trigger("0 0 1 1 *", _utc(2026, 12, 31, 23, 59)) == _utc(2027, 1, 1, 0, 0)


def test_impossible_date_feb_31_raises():
    with pytest.raises(ValueError):
        next_cron_trigger("0 0 31 2 *", _utc(2026, 1, 1, 0, 0))


def test_malformed_expression_raises():
    with pytest.raises(ValueError):
        next_cron_trigger("0 0 * *", _utc(2026, 1, 1, 0, 0))
    with pytest.raises(ValueError):
        next_cron_trigger("60 * * * *", _utc(2026, 1, 1, 0, 0))

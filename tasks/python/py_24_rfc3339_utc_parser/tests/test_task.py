from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
from datetime import timezone
parse_utc = _mod.parse_utc
def test_z_suffix(): assert parse_utc("2026-12-01T10:00:00Z").tzinfo == timezone.utc
def test_plus_offset(): assert parse_utc("2026-12-01T16:00:00+06:00").hour == 10
def test_minus_offset(): assert parse_utc("2026-12-01T05:00:00-05:00").hour == 10
def test_invalid_string():
    with pytest.raises(ValueError): parse_utc("not-a-date")
def test_naive_rejected():
    with pytest.raises(ValueError): parse_utc("2026-12-01T10:00:00")
def test_date_only_rejected():
    with pytest.raises(ValueError): parse_utc("2026-12-01")

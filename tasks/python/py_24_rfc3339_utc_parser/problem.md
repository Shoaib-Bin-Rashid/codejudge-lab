# Strict RFC 3339 Timestamp Normalizer to UTC

## Task
Parse an RFC 3339 timestamp of the form `YYYY-MM-DDTHH:MM:SS` followed by a UTC offset, and return it converted to UTC.

Use only the Python standard library and define exactly this interface:

```python
def parse_utc(ts: str) -> datetime.datetime
```

## Requirements
- The offset is required and is either `Z` or `+HH:MM` / `-HH:MM`.
- Return a timezone-aware `datetime` whose `tzinfo` equals `datetime.timezone.utc` and whose fields are the UTC time (`16:00:00+06:00` becomes hour 10).
- Raise `ValueError` when the string is not a timestamp at all (for example `not-a-date`).
- Raise `ValueError` when the timestamp has no offset (for example `2026-12-01T10:00:00`); a missing offset must not be read as UTC.
- Raise `ValueError` for a date without a time part (for example `2026-12-01`).

## Examples
```python
parse_utc('2026-12-01T16:00:00+06:00').isoformat()  # -> '2026-12-01T10:00:00+00:00'
parse_utc('2026-12-01T05:00:00-05:00').isoformat()  # -> '2026-12-01T10:00:00+00:00'
parse_utc('2026-12-01T10:00:00Z').isoformat()  # -> '2026-12-01T10:00:00+00:00'
parse_utc('2026-12-01T10:00:00')  # raises ValueError
```

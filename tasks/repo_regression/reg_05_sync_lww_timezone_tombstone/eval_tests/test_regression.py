from sync_pkg.merge import merge_record

def test_utc_beats_older_positive_offset():
    dhaka_older = {'id': '1', 'amount_minor': 100, 'updated_at': '2026-06-01T10:00:00+06:00', 'deleted': False}
    utc_newer = {'id': '1', 'amount_minor': 250, 'updated_at': '2026-06-01T05:00:00Z', 'deleted': False}
    assert merge_record(dhaka_older, utc_newer)['amount_minor'] == 250
    assert merge_record(utc_newer, dhaka_older)['amount_minor'] == 250

def test_tombstone_dominates_equal_instant():
    tomb = {'id': '2', 'amount_minor': 500, 'updated_at': '2026-06-01T12:00:00+06:00', 'deleted': True}
    live = {'id': '2', 'amount_minor': 500, 'updated_at': '2026-06-01T06:00:00Z', 'deleted': False}
    assert merge_record(tomb, live)['deleted'] is True
    assert merge_record(live, tomb)['deleted'] is True

# Regression Task 05: Multi-Timezone LWW Skew & Tombstone Resurrection in Offline Sync

`sync_pkg/merge.py` merges local and remote transaction rows. Currently it compares `updated_at` ISO-8601 strings
lexicographically, causing older UTC+06:00 writes (`10:00:00+06:00` = `04:00Z`) to overwrite newer UTC writes
(`05:00:00Z`), and on equal instants a non-deleted record can overwrite a tombstone (`deleted=True`).
Fix `merge_record(local, remote)` to compare true UTC instants and enforce tombstone dominance on equal instants.

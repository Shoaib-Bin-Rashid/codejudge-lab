# Failure Analysis — ts_01_lww_sync_engine

`flawed_subtle.ts` compares ISO timestamps as strings (`r.updatedAtIso > cur.updatedAtIso`). Because `'1' > '0'`, an older UTC+6 timestamp (`10:00:00+06:00` = `04:00Z`) overwrites a newer UTC timestamp (`05:00:00Z`), corrupting cross-timezone sync state.

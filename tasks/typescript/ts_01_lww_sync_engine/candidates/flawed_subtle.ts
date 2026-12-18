import type { SyncRecord } from "../reference";

export function mergeLwwRecords(
  local: readonly SyncRecord[],
  remote: readonly SyncRecord[],
): SyncRecord[] {
  // Subtle bug 1: compares ISO strings lexicographically instead of numeric epoch ms!
  // "2026-06-01T10:00:00+06:00" (04:00 UTC) > "2026-06-01T05:00:00Z" (05:00 UTC) lexicographically!
  // Subtle bug 2: forgets tombstone dominance on timestamp ties!
  const map = new Map<string, SyncRecord>();
  for (const r of [...local, ...remote]) {
    if (Number.isNaN(Date.parse(r.updatedAtIso))) throw new Error("bad ts");
    const cur = map.get(r.id);
    if (!cur || r.updatedAtIso > cur.updatedAtIso) {
      map.set(r.id, { ...r });
    }
  }
  return [...map.values()].sort((a, b) => a.id.localeCompare(b.id));
}

import type { SyncRecord } from "../reference";

export function mergeLwwRecords(
  local: readonly SyncRecord[],
  remote: readonly SyncRecord[],
): SyncRecord[] {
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

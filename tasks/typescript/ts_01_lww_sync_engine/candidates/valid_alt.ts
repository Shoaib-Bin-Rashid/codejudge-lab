import type { SyncRecord } from "../reference";

function toMs(iso: string): number {
  const t = new Date(iso).getTime();
  if (!Number.isFinite(t)) throw new Error("Unparseable timestamp");
  return t;
}

export function mergeLwwRecords(
  local: readonly SyncRecord[],
  remote: readonly SyncRecord[],
): SyncRecord[] {
  const table: Record<string, { rec: SyncRecord; ts: number }> = Object.create(null) as Record<
    string,
    { rec: SyncRecord; ts: number }
  >;

  const ingest = (list: readonly SyncRecord[]): void => {
    for (const item of list) {
      const ts = toMs(item.updatedAtIso);
      const prev = table[item.id];
      if (!prev) {
        table[item.id] = { rec: { ...item }, ts };
        continue;
      }
      const newer =
        ts > prev.ts ||
        (ts === prev.ts && item.deleted && !prev.rec.deleted) ||
        (ts === prev.ts && item.deleted === prev.rec.deleted && item.revisionId > prev.rec.revisionId);
      if (newer) {
        table[item.id] = { rec: { ...item }, ts };
      }
    }
  };

  ingest(local);
  ingest(remote);

  return Object.keys(table)
    .sort()
    .map((k) => table[k]!.rec);
}

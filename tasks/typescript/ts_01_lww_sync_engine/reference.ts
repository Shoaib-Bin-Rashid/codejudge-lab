export interface SyncRecord {
  readonly id: string;
  readonly payload: string;
  readonly updatedAtIso: string;
  readonly deleted: boolean;
  readonly revisionId: string;
}

function parseEpoch(iso: string): number {
  const ms = Date.parse(iso);
  if (Number.isNaN(ms)) {
    throw new Error(`Invalid ISO timestamp: ${iso}`);
  }
  return ms;
}

function beats(candidate: SyncRecord, current: SyncRecord): boolean {
  const candMs = parseEpoch(candidate.updatedAtIso);
  const curMs = parseEpoch(current.updatedAtIso);
  if (candMs !== curMs) return candMs > curMs;
  if (candidate.deleted !== current.deleted) return candidate.deleted;
  return candidate.revisionId > current.revisionId;
}

export function mergeLwwRecords(
  local: readonly SyncRecord[],
  remote: readonly SyncRecord[],
): SyncRecord[] {
  const byId = new Map<string, SyncRecord>();
  for (const rec of [...local, ...remote]) {
    parseEpoch(rec.updatedAtIso);
    const existing = byId.get(rec.id);
    if (!existing || beats(rec, existing)) {
      byId.set(rec.id, { ...rec });
    }
  }
  return [...byId.values()].sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
}

export interface VersionedValue<T> {
  readonly value: T;
  readonly version: number;
}

export type BatchOp<T> =
  | { readonly op: "put"; readonly key: string; readonly value: T; readonly expectedVersion: number }
  | { readonly op: "remove"; readonly key: string; readonly expectedVersion: number };

export type BatchResult =
  | { readonly ok: true; readonly versions: Record<string, number> }
  | { readonly ok: false; readonly conflictKey: string };

export class OCCStore<T> {
  private readonly store = new Map<string, { value: T; version: number }>();

  versionOf(key: string): number {
    return this.store.get(key)?.version ?? 0;
  }

  get(key: string): VersionedValue<T> | null {
    const rec = this.store.get(key);
    return rec ? { value: rec.value, version: rec.version } : null;
  }

  put(key: string, value: T, expectedVersion: number): { ok: true; version: number } | { ok: false } {
    const current = this.versionOf(key);
    if (current !== expectedVersion) {
      return { ok: false };
    }
    const next = current + 1;
    this.store.set(key, { value, version: next });
    return { ok: true, version: next };
  }

  remove(key: string, expectedVersion: number): { ok: true; version: number } | { ok: false } {
    const rec = this.store.get(key);
    if (!rec || rec.version !== expectedVersion) {
      return { ok: false };
    }
    // BUG 1: hard-deletes entry so version resets to 0, breaking tombstone fencing
    this.store.delete(key);
    return { ok: true, version: expectedVersion + 1 };
  }

  commitBatch(ops: readonly BatchOp<T>[]): BatchResult {
    const seen = new Set<string>();
    const versions: Record<string, number> = {};
    // BUG 2: mutates state eagerly in the loop without pre-validation/rollback
    for (const op of ops) {
      if (seen.has(op.key)) {
        return { ok: false, conflictKey: op.key };
      }
      seen.add(op.key);
      const res =
        op.op === "put"
          ? this.put(op.key, op.value, op.expectedVersion)
          : this.remove(op.key, op.expectedVersion);
      if (!res.ok) {
        return { ok: false, conflictKey: op.key };
      }
      versions[op.key] = res.version;
    }
    return { ok: true, versions };
  }
}

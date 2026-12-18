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
  private readonly liveValues = new Map<string, T>();
  private readonly monotonicVersions = new Map<string, number>();

  versionOf(key: string): number {
    return this.monotonicVersions.get(key) ?? 0;
  }

  get(key: string): VersionedValue<T> | null {
    if (!this.liveValues.has(key)) {
      return null;
    }
    return { value: this.liveValues.get(key) as T, version: this.versionOf(key) };
  }

  put(key: string, value: T, expectedVersion: number): { ok: true; version: number } | { ok: false } {
    if (this.versionOf(key) !== expectedVersion) {
      return { ok: false };
    }
    const next = expectedVersion + 1;
    this.monotonicVersions.set(key, next);
    this.liveValues.set(key, value);
    return { ok: true, version: next };
  }

  remove(key: string, expectedVersion: number): { ok: true; version: number } | { ok: false } {
    if (!this.liveValues.has(key) || this.versionOf(key) !== expectedVersion) {
      return { ok: false };
    }
    const next = expectedVersion + 1;
    this.monotonicVersions.set(key, next);
    this.liveValues.delete(key);
    return { ok: true, version: next };
  }

  commitBatch(ops: readonly BatchOp<T>[]): BatchResult {
    // Stage into cloned maps so rollback is guaranteed by dropping staged state
    const stagedValues = new Map(this.liveValues);
    const stagedVersions = new Map(this.monotonicVersions);
    const touched = new Set<string>();
    const versions: Record<string, number> = {};

    for (const op of ops) {
      if (touched.has(op.key)) {
        return { ok: false, conflictKey: op.key };
      }
      touched.add(op.key);
      const curVer = stagedVersions.get(op.key) ?? 0;
      if (op.expectedVersion !== curVer) {
        return { ok: false, conflictKey: op.key };
      }
      if (op.op === "remove") {
        if (!stagedValues.has(op.key)) {
          return { ok: false, conflictKey: op.key };
        }
        stagedValues.delete(op.key);
      } else {
        stagedValues.set(op.key, op.value);
      }
      const next = curVer + 1;
      stagedVersions.set(op.key, next);
      versions[op.key] = next;
    }

    this.liveValues.clear();
    for (const [k, v] of stagedValues) {
      this.liveValues.set(k, v);
    }
    this.monotonicVersions.clear();
    for (const [k, v] of stagedVersions) {
      this.monotonicVersions.set(k, v);
    }
    return { ok: true, versions };
  }
}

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

interface Entry<T> {
  version: number;
  deleted: boolean;
  value?: T;
}

export class OCCStore<T> {
  private readonly entries = new Map<string, Entry<T>>();

  versionOf(key: string): number {
    return this.entries.get(key)?.version ?? 0;
  }

  get(key: string): VersionedValue<T> | null {
    const entry = this.entries.get(key);
    if (!entry || entry.deleted) {
      return null;
    }
    return { value: entry.value as T, version: entry.version };
  }

  put(key: string, value: T, expectedVersion: number): { ok: true; version: number } | { ok: false } {
    const res = this.commitBatch([{ op: "put", key, value, expectedVersion }]);
    if (!res.ok) {
      return { ok: false };
    }
    return { ok: true, version: expectedVersion + 1 };
  }

  remove(key: string, expectedVersion: number): { ok: true; version: number } | { ok: false } {
    const res = this.commitBatch([{ op: "remove", key, expectedVersion }]);
    if (!res.ok) {
      return { ok: false };
    }
    return { ok: true, version: expectedVersion + 1 };
  }

  commitBatch(ops: readonly BatchOp<T>[]): BatchResult {
    const seen = new Set<string>();
    for (const op of ops) {
      if (seen.has(op.key)) {
        return { ok: false, conflictKey: op.key };
      }
      seen.add(op.key);
      const current = this.entries.get(op.key);
      const currentVersion = current?.version ?? 0;
      if (op.expectedVersion !== currentVersion) {
        return { ok: false, conflictKey: op.key };
      }
      if (op.op === "remove" && (!current || current.deleted)) {
        return { ok: false, conflictKey: op.key };
      }
    }

    const versions: Record<string, number> = {};
    for (const op of ops) {
      const nextVersion = (this.entries.get(op.key)?.version ?? 0) + 1;
      if (op.op === "put") {
        this.entries.set(op.key, { version: nextVersion, deleted: false, value: op.value });
      } else {
        this.entries.set(op.key, { version: nextVersion, deleted: true });
      }
      versions[op.key] = nextVersion;
    }
    return { ok: true, versions };
  }
}

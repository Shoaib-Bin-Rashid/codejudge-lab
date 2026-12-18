import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_13_optimistic_concurrency_ledger", () => {
  it("creates and updates keys with strict CAS version fencing", () => {
    const s = new impl.OCCStore<number>();
    expect(s.versionOf("acct:1")).toBe(0);
    expect(s.get("acct:1")).toBeNull();
    expect(s.put("acct:1", 100, 0)).toEqual({ ok: true, version: 1 });
    expect(s.put("acct:1", 150, 1)).toEqual({ ok: true, version: 2 });
    expect(s.get("acct:1")).toEqual({ value: 150, version: 2 });
  });

  it("rejects stale expectedVersion on put without mutating state", () => {
    const s = new impl.OCCStore<string>();
    expect(s.put("k", "v1", 0)).toEqual({ ok: true, version: 1 });
    expect(s.put("k", "stale", 0)).toEqual({ ok: false });
    expect(s.get("k")).toEqual({ value: "v1", version: 1 });
  });

  it("rejects remove on missing key or wrong expectedVersion", () => {
    const s = new impl.OCCStore<string>();
    expect(s.remove("missing", 0)).toEqual({ ok: false });
    s.put("k", "v1", 0);
    expect(s.remove("k", 99)).toEqual({ ok: false });
    expect(s.get("k")).toEqual({ value: "v1", version: 1 });
  });

  it("commits multi-key batch atomically when all versions match", () => {
    const s = new impl.OCCStore<number>();
    s.put("a", 10, 0);
    s.put("b", 20, 0);
    const res = s.commitBatch([
      { op: "put", key: "a", value: 5, expectedVersion: 1 },
      { op: "put", key: "b", value: 25, expectedVersion: 1 },
    ]);
    expect(res).toEqual({ ok: true, versions: { a: 2, b: 2 } });
    expect(s.get("a")?.value).toBe(5);
    expect(s.get("b")?.value).toBe(25);
  });

  it("rejects duplicate keys inside a single batch", () => {
    const s = new impl.OCCStore<number>();
    const res = s.commitBatch([
      { op: "put", key: "x", value: 1, expectedVersion: 0 },
      { op: "put", key: "x", value: 2, expectedVersion: 1 },
    ]);
    expect(res).toEqual({ ok: false, conflictKey: "x" });
    expect(s.get("x")).toBeNull();
  });

  it("preserves monotonic tombstone version after remove so stale version=0 cannot resurrect key", () => {
    const s = new impl.OCCStore<string>();
    expect(s.put("doc", "v1", 0)).toEqual({ ok: true, version: 1 });
    expect(s.remove("doc", 1)).toEqual({ ok: true, version: 2 });
    expect(s.get("doc")).toBeNull();
    expect(s.versionOf("doc")).toBe(2);
    // Stale creator assuming missing key has version 0 MUST fail
    expect(s.put("doc", "resurrected-stale", 0)).toEqual({ ok: false });
    // Only a writer explicitly matching tombstone version 2 may recreate it
    expect(s.put("doc", "v3", 2)).toEqual({ ok: true, version: 3 });
    expect(s.get("doc")).toEqual({ value: "v3", version: 3 });
  });

  it("rolls back entire batch cleanly when a later key fails CAS", () => {
    const s = new impl.OCCStore<number>();
    s.put("src", 100, 0);
    s.put("dst", 50, 0);
    const res = s.commitBatch([
      { op: "put", key: "src", value: 60, expectedVersion: 1 },
      { op: "put", key: "dst", value: 90, expectedVersion: 99 }, // conflict on 2nd op!
    ]);
    expect(res).toEqual({ ok: false, conflictKey: "dst" });
    // First op MUST NOT have persisted!
    expect(s.get("src")).toEqual({ value: 100, version: 1 });
    expect(s.get("dst")).toEqual({ value: 50, version: 1 });
  });

  it("rejects double remove on an already-tombstoned key", () => {
    const s = new impl.OCCStore<string>();
    s.put("k", "a", 0);
    expect(s.remove("k", 1)).toEqual({ ok: true, version: 2 });
    expect(s.remove("k", 2)).toEqual({ ok: false });
    expect(s.versionOf("k")).toBe(2);
  });
});

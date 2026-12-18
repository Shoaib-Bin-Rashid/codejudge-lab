import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_01_lww_sync_engine", () => {
  it("merges disjoint records sorted by id", () => {
    const out = impl.mergeLwwRecords(
      [{ id: "b", payload: "B", updatedAtIso: "2026-06-01T01:00:00Z", deleted: false, revisionId: "r1" }],
      [{ id: "a", payload: "A", updatedAtIso: "2026-06-01T02:00:00Z", deleted: false, revisionId: "r2" }],
    );
    expect(out.map((r) => r.id)).toEqual(["a", "b"]);
  });

  it("compares timestamps across timezone offsets numerically, not lexicographically", () => {
    // 10:00+06:00 is 04:00Z (OLDER), 05:00Z is NEWER!
    const olderDhaka = {
      id: "tx1",
      payload: "older-dhaka",
      updatedAtIso: "2026-06-01T10:00:00+06:00",
      deleted: false,
      revisionId: "r2",
    };
    const newerUtc = {
      id: "tx1",
      payload: "newer-utc",
      updatedAtIso: "2026-06-01T05:00:00Z",
      deleted: false,
      revisionId: "r1",
    };
    const out = impl.mergeLwwRecords([olderDhaka], [newerUtc]);
    expect(out[0]?.payload).toBe("newer-utc");
  });

  it("enforces tombstone dominance on equal instant across different timezone formats", () => {
    // 12:00+06:00 === 06:00Z
    const active = {
      id: "tx1",
      payload: "alive",
      updatedAtIso: "2026-06-01T12:00:00+06:00",
      deleted: false,
      revisionId: "z9",
    };
    const tomb = {
      id: "tx1",
      payload: "deleted",
      updatedAtIso: "2026-06-01T06:00:00Z",
      deleted: true,
      revisionId: "a1",
    };
    expect(impl.mergeLwwRecords([active], [tomb])[0]?.deleted).toBe(true);
    expect(impl.mergeLwwRecords([tomb], [active])[0]?.deleted).toBe(true);
  });

  it("breaks exact ties with same deleted flag by revisionId", () => {
    const a = { id: "tx1", payload: "v1", updatedAtIso: "2026-06-01T06:00:00Z", deleted: false, revisionId: "r1" };
    const b = { id: "tx1", payload: "v2", updatedAtIso: "2026-06-01T06:00:00Z", deleted: false, revisionId: "r2" };
    expect(impl.mergeLwwRecords([a], [b])[0]?.payload).toBe("v2");
    expect(impl.mergeLwwRecords([b], [a])[0]?.payload).toBe("v2");
  });

  it("rejects invalid ISO timestamps", () => {
    expect(() =>
      impl.mergeLwwRecords(
        [{ id: "1", payload: "x", updatedAtIso: "not-a-date", deleted: false, revisionId: "r1" }],
        [],
      ),
    ).toThrow();
  });

  it("does not mutate caller records", () => {
    const local = [{ id: "1", payload: "orig", updatedAtIso: "2026-06-01T01:00:00Z", deleted: false, revisionId: "r1" }];
    const out = impl.mergeLwwRecords(local, []);
    expect(out[0]).not.toBe(local[0]);
  });

  it("handles millisecond fractional seconds accurately", () => {
    const a = { id: "1", payload: "early", updatedAtIso: "2026-06-01T01:00:00.090Z", deleted: false, revisionId: "r1" };
    const b = { id: "1", payload: "late", updatedAtIso: "2026-06-01T01:00:00.120Z", deleted: false, revisionId: "r2" };
    expect(impl.mergeLwwRecords([a], [b])[0]?.payload).toBe("late");
  });

  it("returns empty array for empty inputs", () => {
    expect(impl.mergeLwwRecords([], [])).toEqual([]);
  });
});

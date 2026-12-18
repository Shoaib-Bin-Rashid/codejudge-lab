import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_11_json_patch_rfc6902", () => {
  it("applies add, replace, remove, and test cleanly", () => {
    const res = impl.applyJsonPatch({ user: { name: "Ada", role: "guest" } }, [
      { op: "test", path: "/user/role", value: "guest" },
      { op: "replace", path: "/user/role", value: "engineer" },
      { op: "add", path: "/user/active", value: true },
      { op: "remove", path: "/user/name" },
    ]);
    expect(res).toEqual({ user: { role: "engineer", active: true } });
  });

  it("rolls back atomically without mutating original doc on failed test op", () => {
    const doc = { user: { balance: 100 } };
    expect(() =>
      impl.applyJsonPatch(doc, [
        { op: "replace", path: "/user/balance", value: 999 },
        { op: "test", path: "/user/balance", value: 500 },
      ]),
    ).toThrow();
    expect(doc).toEqual({ user: { balance: 100 } });
  });

  it("blocks __proto__ and constructor prototype pollution", () => {
    expect(() => impl.applyJsonPatch({}, [{ op: "add", path: "/__proto__/polluted", value: true }])).toThrow();
    expect(() => impl.applyJsonPatch({}, [{ op: "add", path: "/constructor/prototype", value: {} }])).toThrow();
  });

  it("unescapes RFC 6901 ~1 before ~0 so ~01 becomes ~1", () => {
    const res = impl.applyJsonPatch({ "a/b": 1, "~1": 2 }, [
      { op: "replace", path: "/a~1b", value: 10 },
      { op: "replace", path: "/~01", value: 20 },
    ]);
    expect(res).toEqual({ "a/b": 10, "~1": 20 });
  });

  it("rejects replace on missing key", () => {
    expect(() => impl.applyJsonPatch({ a: 1 }, [{ op: "replace", path: "/missing", value: 2 }])).toThrow();
  });

  it("rejects remove on missing key", () => {
    expect(() => impl.applyJsonPatch({ a: 1 }, [{ op: "remove", path: "/missing" }])).toThrow();
  });

  it("performs structural deep equality in test op", () => {
    const res = impl.applyJsonPatch({ cfg: { tags: ["a", "b"] } }, [
      { op: "test", path: "/cfg", value: { tags: ["a", "b"] } },
      { op: "add", path: "/ok", value: true },
    ]);
    expect(res["ok"]).toBe(true);
  });

  it("does not share nested references with input doc", () => {
    const doc = { nested: { x: 1 } };
    const out = impl.applyJsonPatch(doc, []);
    (out["nested"] as Record<string, unknown>)["x"] = 99;
    expect(doc.nested.x).toBe(1);
  });
});

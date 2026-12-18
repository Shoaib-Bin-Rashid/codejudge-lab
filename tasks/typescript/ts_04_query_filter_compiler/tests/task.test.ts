import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_04_query_filter_compiler", () => {
  it("matches valid nested own property", () => {
    expect(impl.matchesFilter({ user: { role: "analyst", active: true } }, "user.role", "analyst")).toBe(true);
    expect(impl.matchesFilter({ user: { role: "analyst" } }, "user.role", "admin")).toBe(false);
  });

  it("blocks __proto__ traversal", () => {
    expect(impl.matchesFilter({}, "__proto__", Object.prototype)).toBe(false);
  });

  it("blocks constructor.name traversal", () => {
    expect(impl.matchesFilter({ a: 1 }, "constructor.name", "Object")).toBe(false);
  });

  it("blocks inherited Object.prototype methods like toString", () => {
    expect(impl.matchesFilter({ a: 1 }, "toString", Object.prototype.toString)).toBe(false);
  });

  it("handles missing intermediate keys safely", () => {
    expect(impl.matchesFilter({ user: null }, "user.role", undefined)).toBe(false);
    expect(impl.matchesFilter({}, "a.b.c", undefined)).toBe(false);
  });

  it("matches explicit undefined own property only if own", () => {
    expect(impl.matchesFilter({ a: undefined }, "a", undefined)).toBe(true);
    expect(impl.matchesFilter({}, "a", undefined)).toBe(false);
  });

  it("rejects empty or malformed paths", () => {
    expect(impl.matchesFilter({ "": 1 }, "", 1)).toBe(false);
    expect(impl.matchesFilter({ a: { b: 1 } }, "a..b", 1)).toBe(false);
  });

  it("supports falsy own values (0, false, empty string)", () => {
    expect(impl.matchesFilter({ count: 0, flag: false, tag: "" }, "count", 0)).toBe(true);
    expect(impl.matchesFilter({ count: 0, flag: false, tag: "" }, "flag", false)).toBe(true);
    expect(impl.matchesFilter({ count: 0, flag: false, tag: "" }, "tag", "")).toBe(true);
  });
});

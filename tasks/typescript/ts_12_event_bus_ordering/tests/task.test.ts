import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_12_event_bus_ordering", () => {
  it("invokes handlers in registration order", () => {
    const bus = new impl.EventBus<number>();
    const seen: string[] = [];
    bus.on("tick", (n) => seen.push(`a:${n}`));
    bus.on("tick", (n) => seen.push(`b:${n}`));
    expect(bus.emit("tick", 7)).toEqual([]);
    expect(seen).toEqual(["a:7", "b:7"]);
  });

  it("does not skip next handler when first handler unsubscribes itself during emit", () => {
    const bus = new impl.EventBus<string>();
    const calls: string[] = [];
    let unsub1!: () => void;
    unsub1 = bus.on("go", (v) => {
      calls.push(`h1:${v}`);
      unsub1();
    });
    bus.on("go", (v) => calls.push(`h2:${v}`));
    bus.on("go", (v) => calls.push(`h3:${v}`));
    bus.emit("go", "x");
    expect(calls).toEqual(["h1:x", "h2:x", "h3:x"]);
    expect(bus.listenerCount("go")).toBe(2);
  });

  it("does not invoke handlers added mid-emit during current dispatch", () => {
    const bus = new impl.EventBus<string>();
    const calls: string[] = [];
    bus.on("ev", () => {
      calls.push("first");
      bus.on("ev", () => calls.push("late"));
    });
    bus.emit("ev", "1");
    expect(calls).toEqual(["first"]);
    bus.emit("ev", "2");
    expect(calls).toEqual(["first", "first", "late"]);
  });

  it("isolates throwing handler so downstream handlers still execute", () => {
    const bus = new impl.EventBus<number>();
    const calls: number[] = [];
    bus.on("calc", (n) => calls.push(n));
    bus.on("calc", () => {
      throw new Error("boom");
    });
    bus.on("calc", (n) => calls.push(n * 2));
    const errs = bus.emit("calc", 5);
    expect(calls).toEqual([5, 10]);
    expect(errs).toHaveLength(1);
    expect(errs[0]?.message).toBe("boom");
  });

  it("idempotent unsubscribe is safe to call twice", () => {
    const bus = new impl.EventBus<string>();
    const off = bus.on("a", () => {});
    off();
    off();
    expect(bus.listenerCount("a")).toBe(0);
  });

  it("emitting event with no listeners returns empty errors", () => {
    const bus = new impl.EventBus<string>();
    expect(bus.emit("nobody", "hi")).toEqual([]);
  });

  it("isolates distinct event channels", () => {
    const bus = new impl.EventBus<string>();
    let a = 0;
    let b = 0;
    bus.on("a", () => { a += 1; });
    bus.on("b", () => { b += 1; });
    bus.emit("a", "x");
    expect([a, b]).toEqual([1, 0]);
  });

  it("tracks listenerCount accurately", () => {
    const bus = new impl.EventBus<number>();
    const u1 = bus.on("k", () => {});
    const u2 = bus.on("k", () => {});
    expect(bus.listenerCount("k")).toBe(2);
    u1();
    expect(bus.listenerCount("k")).toBe(1);
    u2();
    expect(bus.listenerCount("k")).toBe(0);
  });
});

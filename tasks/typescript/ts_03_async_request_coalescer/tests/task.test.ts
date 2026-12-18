import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_03_async_request_coalescer", () => {
  it("coalesces concurrent calls for same key into one fetcher call", async () => {
    const c = new impl.RequestCoalescer();
    let calls = 0;
    const fetch = async () => {
      calls += 1;
      await new Promise((r) => setTimeout(r, 15));
      return 42;
    };
    const [a, b, d] = await Promise.all([c.run("k", fetch), c.run("k", fetch), c.run("k", fetch)]);
    expect([a, b, d]).toEqual([42, 42, 42]);
    expect(calls).toBe(1);
    expect(c.inFlightCount()).toBe(0);
  });

  it("runs fresh call after previous settled", async () => {
    const c = new impl.RequestCoalescer();
    let n = 0;
    expect(await c.run("k", async () => ++n)).toBe(1);
    expect(await c.run("k", async () => ++n)).toBe(2);
  });

  it("evicts key on rejection so subsequent retries succeed", async () => {
    const c = new impl.RequestCoalescer();
    let attempt = 0;
    await expect(
      c.run("k", async () => {
        attempt += 1;
        throw new Error("transient-503");
      }),
    ).rejects.toThrow("transient-503");
    expect(c.inFlightCount()).toBe(0);

    const val = await c.run("k", async () => {
      attempt += 1;
      return "recovered";
    });
    expect(val).toBe("recovered");
    expect(attempt).toBe(2);
  });

  it("does not block distinct keys", async () => {
    const c = new impl.RequestCoalescer();
    const [x, y] = await Promise.all([c.run("a", async () => "A"), c.run("b", async () => "B")]);
    expect([x, y]).toEqual(["A", "B"]);
  });

  it("handles synchronous throws inside fetcher cleanly", async () => {
    const c = new impl.RequestCoalescer();
    await expect(
      c.run("sync", () => {
        throw new Error("boom");
      }),
    ).rejects.toThrow("boom");
    expect(c.inFlightCount()).toBe(0);
    expect(await c.run("sync", async () => "ok")).toBe("ok");
  });

  it("propagates rejection to all coalesced waiters", async () => {
    const c = new impl.RequestCoalescer();
    const fail = async () => {
      await new Promise((r) => setTimeout(r, 10));
      throw new Error("shared-fail");
    };
    const results = await Promise.allSettled([c.run("x", fail), c.run("x", fail)]);
    expect(results.every((r) => r.status === "rejected")).toBe(true);
    expect(c.inFlightCount()).toBe(0);
  });

  it("tracks inFlightCount accurately during execution", async () => {
    const c = new impl.RequestCoalescer();
    let release!: () => void;
    const gate = new Promise<string>((r) => {
      release = () => r("done");
    });
    const p = c.run("hold", () => gate);
    expect(c.inFlightCount()).toBe(1);
    release();
    expect(await p).toBe("done");
    expect(c.inFlightCount()).toBe(0);
  });

  it("supports falsy return values cleanly", async () => {
    const c = new impl.RequestCoalescer();
    expect(await c.run("zero", async () => 0)).toBe(0);
    expect(await c.run("empty", async () => "")).toBe("");
  });
});

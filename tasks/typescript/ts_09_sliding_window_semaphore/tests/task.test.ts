import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_09_sliding_window_semaphore", () => {
  it("enforces max concurrency cap", async () => {
    const sem = new impl.AsyncSemaphore(2);
    const r1 = await sem.acquire();
    const r2 = await sem.acquire();
    expect(sem.available()).toBe(0);
    let thirdAcquired = false;
    const p3 = sem.acquire().then((r) => {
      thirdAcquired = true;
      return r;
    });
    await Promise.resolve();
    expect(thirdAcquired).toBe(false);
    expect(sem.waiting()).toBe(1);
    r1();
    const r3 = await p3;
    expect(thirdAcquired).toBe(true);
    r2();
    r3();
    expect(sem.available()).toBe(2);
  });

  it("makes release idempotent (double-release does not inflate permits)", async () => {
    const sem = new impl.AsyncSemaphore(1);
    const rel = await sem.acquire();
    rel();
    rel();
    rel();
    expect(sem.available()).toBe(1);
  });

  it("double-release does not wake two queued waiters", async () => {
    const sem = new impl.AsyncSemaphore(1);
    const rel1 = await sem.acquire();
    const woken: string[] = [];
    const pA = sem.acquire().then((r) => {
      woken.push("A");
      return r;
    });
    const pB = sem.acquire().then((r) => {
      woken.push("B");
      return r;
    });
    rel1();
    rel1(); // second call MUST be no-op!
    const relA = await pA;
    await Promise.resolve();
    expect(woken).toEqual(["A"]);
    expect(sem.waiting()).toBe(1);
    relA();
    const relB = await pB;
    expect(woken).toEqual(["A", "B"]);
    relB();
  });

  it("wakes queued waiters in strict FIFO order", async () => {
    const sem = new impl.AsyncSemaphore(1);
    const hold = await sem.acquire();
    const order: number[] = [];
    const p1 = sem.acquire().then((r) => { order.push(1); r(); });
    const p2 = sem.acquire().then((r) => { order.push(2); r(); });
    const p3 = sem.acquire().then((r) => { order.push(3); r(); });
    hold();
    await Promise.all([p1, p2, p3]);
    expect(order).toEqual([1, 2, 3]);
  });

  it("rejects invalid maxPermits", () => {
    expect(() => new impl.AsyncSemaphore(0)).toThrow(RangeError);
    expect(() => new impl.AsyncSemaphore(-2)).toThrow(RangeError);
    expect(() => new impl.AsyncSemaphore(1.5)).toThrow(RangeError);
  });

  it("tracks available and waiting accurately", async () => {
    const sem = new impl.AsyncSemaphore(3);
    expect(sem.available()).toBe(3);
    expect(sem.waiting()).toBe(0);
    const a = await sem.acquire();
    expect(sem.available()).toBe(2);
    a();
    expect(sem.available()).toBe(3);
  });

  it("handles burst of 10 tasks with max 2 active", async () => {
    const sem = new impl.AsyncSemaphore(2);
    let cur = 0;
    let peak = 0;
    await Promise.all(
      Array.from({ length: 10 }, async () => {
        const rel = await sem.acquire();
        cur += 1;
        peak = Math.max(peak, cur);
        await new Promise((r) => setTimeout(r, 2));
        cur -= 1;
        rel();
      }),
    );
    expect(peak).toBeLessThanOrEqual(2);
    expect(sem.available()).toBe(2);
  });

  it("starts with full permits", () => {
    expect(new impl.AsyncSemaphore(5).available()).toBe(5);
  });
});

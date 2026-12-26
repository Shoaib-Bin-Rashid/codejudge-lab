# Task ts_09: Bounded Async Semaphore with Double-Release Guard (TypeScript)

## Problem Statement
Implement and export (named export) `class AsyncSemaphore` with constructor `new AsyncSemaphore(maxPermits: number)`:
- The constructor throws `RangeError` if `!Number.isSafeInteger(maxPermits) || maxPermits <= 0`.
- `acquire(): Promise<() => void>`: acquires 1 permit (queueing waiters strictly FIFO if none available) and resolves to an **idempotent single-use `release()` function**! Bookkeeping happens synchronously inside the `acquire()` call: if a permit is free it is taken immediately (`available()` drops by 1), otherwise the caller is appended to the wait queue (`waiting()` rises by 1) and its promise stays pending until a permit is handed to it.
- **Double-Release Protection:** Calling the returned `release()` more than once MUST be a safe no-op (MUST NEVER inflate `available()` past `maxPermits` or wake extra waiters!).
- **Release semantics (synchronous):** the first call of a `release()` hands its permit directly to the oldest queued waiter if there is one (that waiter leaves the queue, its `acquire()` promise resolves, `available()` is unchanged); otherwise `available()` increases by 1. Exactly one waiter is woken per released permit.
- `available(): number` is the number of free permits (starts at `maxPermits`, never exceeds it) and `waiting(): number` is the number of queued `acquire()` calls not yet granted a permit.

## Example
`const sem = new AsyncSemaphore(1); const r1 = await sem.acquire();` -> `available() === 0`. `const p2 = sem.acquire(); const p3 = sem.acquire();` -> both pending, `waiting() === 2`. `r1(); r1();` -> only `p2` resolves, `waiting() === 1`, `available() === 0`. `(await p2)();` -> `p3` resolves. `(await p3)();` -> `available() === 1`, `waiting() === 0`.

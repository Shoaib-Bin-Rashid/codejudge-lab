# Task ts_09: Bounded Async Semaphore with Double-Release Guard (TypeScript)

## Problem Statement
Implement `class AsyncSemaphore(maxPermits: number)`:
- Throws `RangeError` if `!Number.isSafeInteger(maxPermits) || maxPermits <= 0`.
- `acquire(): Promise<() => void>`: acquires 1 permit (queueing waiters strictly FIFO if none available) and resolves to an **idempotent single-use `release()` function**!
- **Double-Release Protection:** Calling the returned `release()` more than once MUST be a safe no-op (MUST NEVER inflate `available()` past `maxPermits` or wake extra waiters!).
- `available(): number` and `waiting(): number`.

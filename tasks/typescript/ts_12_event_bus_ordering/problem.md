# Task ts_12: Re-Entrant-Safe Event Bus with Handler Error Isolation (TypeScript)

## Problem Statement
Implement and export (named export) `class EventBus<T>` (constructor takes no arguments; each event name is an independent channel):
- `on(event: string, handler: (payload: T) => void): () => void`: subscribes `handler` and returns an idempotent unsubscribe function (calling it again is a no-op). Unsubscribing takes effect for later `emit()` calls and for `listenerCount()` immediately.
- `emit(event: string, payload: T): Error[]`:
  1. Invokes all handlers registered at the **start** of `emit()` in registration order.
  2. **Re-Entrant Safe Snapshot:** If handler #1 unsubscribes itself or another handler during `emit()`, iteration MUST NOT skip handler #2 (index-shift bug!). Also, a handler subscribed *during* `emit()` MUST NOT run during the current dispatch!
  3. **Exception Isolation:** If handler #1 throws an `Error`, catch it, collect it into the returned `Error[]` list, and **still invoke handler #2 and #3**! The thrown `Error` object itself is collected (in handler order); a thrown non-`Error` value is wrapped as `new Error(String(value))`. `emit()` itself never throws.
  4. Returns array of caught errors (`[]` if all succeeded or the event has no handlers).
- `listenerCount(event: string): number`: number of handlers currently subscribed to `event` (`0` for an unknown event).

## Example
`const bus = new EventBus<number>(); const log: number[] = [];` After `bus.on("t", (n) => log.push(n))`, `bus.on("t", () => { throw new Error("boom"); })` and `const off = bus.on("t", (n) => log.push(n * 2))`: `bus.emit("t", 3)` returns one error with `message === "boom"` and `log` is `[3, 6]`; `bus.listenerCount("t") === 3`; after `off(); off();` it is `2`; `bus.emit("other", 1)` returns `[]`.

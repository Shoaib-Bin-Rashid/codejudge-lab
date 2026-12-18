# Task ts_12: Re-Entrant-Safe Event Bus with Handler Error Isolation (TypeScript)

## Problem Statement
Implement `class EventBus<T>`:
- `on(event: string, handler: (payload: T) => void): () => void`: subscribes `handler` and returns an idempotent unsubscribe function.
- `emit(event: string, payload: T): Error[]`:
  1. Invokes all handlers registered at the **start** of `emit()` in registration order.
  2. **Re-Entrant Safe Snapshot:** If handler #1 unsubscribes itself or another handler during `emit()`, iteration MUST NOT skip handler #2 (index-shift bug!). Also, a handler subscribed *during* `emit()` MUST NOT run during the current dispatch!
  3. **Exception Isolation:** If handler #1 throws an `Error`, catch it, collect it into the returned `Error[]` list, and **still invoke handler #2 and #3**!
  4. Returns array of caught errors (`[]` if all succeeded).

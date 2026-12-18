# Task ts_03: In-Flight Async Request Coalescer / Singleflight (TypeScript)

## Problem Statement
Implement `class RequestCoalescer`:
- `run<T>(key: string, fetcher: () => Promise<T>): Promise<T>`:
  1. If an execution for `key` is currently **in flight**, return the same in-flight promise WITHOUT invoking `fetcher` a second time.
  2. Once the promise **settles** (resolves OR rejects), remove `key` from the in-flight map so subsequent calls invoke `fetcher` fresh (never permanently cache errors or stale results!).
  3. Concurrent requests for **different** keys run independently in parallel.
  4. `inFlightCount(): number` returns the number of currently active keys.

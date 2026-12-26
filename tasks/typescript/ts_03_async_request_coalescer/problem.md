# Task ts_03: In-Flight Async Request Coalescer / Singleflight (TypeScript)

## Problem Statement
Implement and export (named export) `class RequestCoalescer` (constructor takes no arguments):
- `run<T>(key: string, fetcher: () => Promise<T>): Promise<T>`:
  1. If an execution for `key` is currently **in flight**, return the same in-flight promise WITHOUT invoking `fetcher` a second time.
  2. Once the promise **settles** (resolves OR rejects), remove `key` from the in-flight map so subsequent calls invoke `fetcher` fresh (never permanently cache errors or stale results!).
  3. Concurrent requests for **different** keys run independently in parallel.
  4. All callers coalesced onto one execution receive the same outcome: the resolved value (including falsy values such as `0` or `""`), or the same rejection.
  5. If `fetcher` throws synchronously, `run` MUST NOT throw; it returns a promise rejected with that error, and the key is not left in flight.
  6. No failure may surface as an unhandled promise rejection: any promise derived internally (e.g. for cleanup) must either be the one returned to callers or have its rejection handled.
- `inFlightCount(): number` returns the number of currently active keys. It is `1` synchronously after `run()` returns for a fetcher whose promise is still pending, and the key must already be removed by the time a caller awaiting the returned promise observes the result or the error.

## Example
`const c = new RequestCoalescer();` Three concurrent `c.run("k", fetch)` calls where `fetch` resolves `42` after 15 ms -> `fetch` is invoked once, all three resolve `42`, and `c.inFlightCount()` is `0` afterwards. A later `c.run("k", fetch)` invokes `fetch` again. If the first `c.run("k", f)` rejects with `Error("transient-503")`, the next `c.run("k", g)` invokes `g` and resolves with its value.

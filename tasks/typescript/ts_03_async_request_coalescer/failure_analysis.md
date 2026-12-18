# Failure Analysis — ts_03_async_request_coalescer

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
Deletes the key only inside `.then(...)` on fulfillment, omitting rejection cleanup and synchronous throw wrapping.

## Why Naive Tests Miss It
- Happy-path coalescing, sequential refresh, distinct keys, and falsy values all pass (`5/8` tests pass).

## Failing Benchmark Tests
- `evicts key on rejection so subsequent retries succeed`
- `handles synchronous throws inside fetcher cleanly`
- `propagates rejection to all coalesced waiters`

## Engineering Fix
Wrap invocation in `Promise.resolve().then(() => fetcher()).finally(() => { if (inflight.get(key) === p) inflight.delete(key); })`.

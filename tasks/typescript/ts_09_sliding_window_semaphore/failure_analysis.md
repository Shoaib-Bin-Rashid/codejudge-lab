# Failure Analysis — ts_09_sliding_window_semaphore

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
1. Lacks an idempotency flag in `release()`, so accidental double-release inflates `permits` beyond `maxPermits` and wakes multiple queued waiters simultaneously.
2. Uses `.pop()` (LIFO stack) instead of `.shift()` (FIFO queue), starving early waiters under contention.

## Why Naive Tests Miss It
- Basic cap enforcement, burst peak, constructor checks, and counters all pass (`5/8` tests pass).

## Failing Benchmark Tests
- `makes release idempotent (double-release does not inflate permits)`
- `double-release does not wake two queued waiters`
- `wakes queued waiters in strict FIFO order`

## Engineering Fix
Bind a per-acquisition `released` boolean closure inside `makeRelease()` and dequeue waiters with `.shift()`.

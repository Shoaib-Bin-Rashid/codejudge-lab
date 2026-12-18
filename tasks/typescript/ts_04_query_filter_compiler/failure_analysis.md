# Failure Analysis — ts_04_query_filter_compiler

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
Walks `cur = cur[seg]` directly across JavaScript's prototype chain with no own-property check and no blocked-segment guard.

## Why Naive Tests Miss It
- Normal nested lookups, missing intermediate null checks, and falsy value tests pass (`5/8` tests pass).

## Failing Benchmark Tests
- `blocks __proto__ traversal`
- `blocks constructor.name traversal`
- `blocks inherited Object.prototype methods like toString`
- `matches explicit undefined own property only if own`

## Engineering Fix
Reject empty or blocked segments (`__proto__`, `constructor`, `prototype`) and verify `Object.prototype.hasOwnProperty.call(cur, seg)` at every traversal step.

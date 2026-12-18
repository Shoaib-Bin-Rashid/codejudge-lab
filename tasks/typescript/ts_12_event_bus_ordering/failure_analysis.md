# Failure Analysis — ts_12_event_bus_ordering

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
1. Iterates the live array with an index loop, so when handler #1 unsubscribes via `arr.splice(0, 1)`, handler #2 shifts to index `0` and gets skipped as `i` advances to `1`!
2. Mid-emit `bus.on()` appends to the live array and executes immediately in the same dispatch.
3. Uncaught exceptions abort all subsequent subscribers.

## Why Naive Tests Miss It
- Ordering, idempotent unsubscribe, empty emit, channel isolation, and counts all pass (`5/8` tests pass).

## Failing Benchmark Tests
- `does not skip next handler when first handler unsubscribes itself during emit`
- `does not invoke handlers added mid-emit during current dispatch`
- `isolates throwing handler so downstream handlers still execute`

## Engineering Fix
Iterate a frozen snapshot (`[...live]` / `list.slice()`) and wrap each invocation in `try / catch`, collecting thrown errors.

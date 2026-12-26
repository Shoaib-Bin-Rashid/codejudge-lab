# Failure Analysis — cpp_04_lru_evictor

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
1. `put()` updates `it->second->second = v` in place without splicing the node to the MRU front, causing recently updated hot keys to be evicted prematurely.
2. `erase()` deletes the key from `index_` but leaves the orphan node in `items_`, permanently leaking capacity slots.

## Why Naive Tests Miss It
- Simple insert/get/peek tests pass (`3/6` checks pass).

## Failing Benchmark Tests
- `update_promotes_mru`
- `erase_works`
- `erase_reclaims_capacity`

## Engineering Fix
Always `items_.splice(items_.begin(), items_, it->second)` on `put()` updates, and call `items_.erase(it->second)` before `index_.erase(it)` in `erase()`.

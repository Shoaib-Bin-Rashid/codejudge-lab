# Failure Analysis — cpp_05_trie_prefix_router

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
Matches routes using raw character prefixes (`path.rfind(prefix, 0) == 0`), allowing sibling paths like `/apiv2`, `/api-admin/delete`, and `/admin-public` to match `/api` and `/admin`.

## Why Naive Tests Miss It
- Standard root, exact, and nested sub-path lookups all pass (`5/8` checks pass).

## Failing Benchmark Checks
- `no_partial_segment_bypass_apiv2`
- `no_partial_segment_bypass_hyphen`
- `unmatched_sibling_returns_empty`

## Engineering Fix
Tokenize paths into `/`-delimited segments inside a segment trie (or check exact equality / next-char `'/'` boundary after normalization).

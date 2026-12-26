# Failure Analysis — ts_11_json_patch_rfc6902

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
1. Mutates `doc` in place so a failed `test` op leaves earlier mutations permanently corrupting the caller's object.
2. Permits `/__proto__/polluted` prototype-pollution paths.
3. Unescapes `~0` before `~1`, turning `~01` into `/` instead of `~1`.
4. Uses reference equality `!==` in `test` op, failing on nested object equality.

## Why Naive Tests Miss It
- Basic flat add/replace/remove/test passes (`1/8` — plus happy-path mutations).

## Failing Benchmark Tests
- `rolls back atomically without mutating original doc on failed test op`
- `blocks __proto__ and constructor prototype pollution`
- `unescapes RFC 6901 ~1 before ~0 so ~01 becomes ~1`
- `rejects replace on missing key`
- `rejects remove on missing key`
- `performs structural deep equality in test op`
- `does not share nested references with input doc`

## Engineering Fix
Clone `doc` with `structuredClone` first, block prototype keys, unescape `~1` before `~0`, and enforce own-property existence + structural equality.

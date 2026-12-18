# Task ts_11: Atomic RFC 6902 JSON Patch Applier (TypeScript)

## Problem Statement
Implement `applyJsonPatch(doc: Record<string, unknown>, ops: readonly PatchOp[]): Record<string, unknown>`:
Supports RFC 6902 operations `add`, `remove`, `replace`, and `test` on JSON-pointer paths (e.g. `"/user/name"`, with `~1` -> `/` and `~0` -> `~`).
1. **Atomicity & Immutability:** Must NEVER mutate caller's `doc` (even partially when op #2 `test` fails after op #1 `replace` succeeded!).
2. **Prototype Pollution Defense:** Any path token equal to `"__proto__"`, `"constructor"`, or `"prototype"` MUST throw `Error`!
3. **`replace` & `remove` Existence:** Target key MUST already exist as an own property, else throw `Error`.
4. **`test` Deep Equality:** Uses strict JSON structural equality; mismatch throws `Error` and leaves original `doc` untouched.

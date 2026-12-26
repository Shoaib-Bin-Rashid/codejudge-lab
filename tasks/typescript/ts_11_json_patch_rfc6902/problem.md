# Task ts_11: Atomic RFC 6902 JSON Patch Applier (TypeScript)

## Problem Statement
Implement and export (named export) `applyJsonPatch(doc: Record<string, unknown>, ops: readonly PatchOp[]): Record<string, unknown>`, where `PatchOp` is `{ op: "add"; path: string; value: unknown } | { op: "replace"; path: string; value: unknown } | { op: "remove"; path: string } | { op: "test"; path: string; value: unknown }`. Operations are applied in order to a deep copy of `doc`, and that copy is returned:
Supports RFC 6902 operations `add`, `remove`, `replace`, and `test` on JSON-pointer paths (e.g. `"/user/name"`, with `~1` -> `/` and `~0` -> `~`; `~1` is replaced first, then `~0`, so the token `~01` decodes to `~1`). A path must start with `/` and name at least one token. Only object members are addressed (array elements are outside the input domain): each parent token must be an existing own property, and the parent of the final key must be a non-array object, else throw `Error`. `add` sets the final key on its parent (creating or overwriting it).
1. **Atomicity & Immutability:** Must NEVER mutate caller's `doc` (even partially when op #2 `test` fails after op #1 `replace` succeeded!). The returned document shares no nested object or array references with `doc`, even when `ops` is empty (mutating the result must not affect `doc`).
2. **Prototype Pollution Defense:** Any path token equal to `"__proto__"`, `"constructor"`, or `"prototype"` MUST throw `Error`!
3. **`replace` & `remove` Existence:** Target key MUST already exist as an own property, else throw `Error`.
4. **`test` Deep Equality:** The target key must exist as an own property and its value must equal `value` by strict JSON structural equality (nested objects and arrays compared by content; comparing objects whose keys appear in a different order is outside the input domain); a missing key or a mismatch throws `Error` and leaves original `doc` untouched.

## Examples
- `applyJsonPatch({ a: { b: 1 } }, [{ op: "test", path: "/a", value: { b: 1 } }, { op: "replace", path: "/a/b", value: 2 }, { op: "add", path: "/c", value: [1] }])` -> `{ a: { b: 2 }, c: [1] }`.
- `applyJsonPatch({ "a/b": 1, "~1": 2 }, [{ op: "replace", path: "/a~1b", value: 10 }, { op: "remove", path: "/~01" }])` -> `{ "a/b": 10 }`.
- `applyJsonPatch({ a: 1 }, [{ op: "replace", path: "/missing", value: 2 }])` and `applyJsonPatch({}, [{ op: "add", path: "/__proto__/x", value: 1 }])` throw.

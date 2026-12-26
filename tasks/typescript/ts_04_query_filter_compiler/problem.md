# Task ts_04: Prototype-Safe Nested Property Filter Evaluator (TypeScript)

## Problem Statement
Implement and export (named export) `matchesFilter(record: Record<string, unknown>, path: string, expected: unknown): boolean` (never throws):
- Resolves dot-separated `path` (e.g., `"user.role"`) on `record` and checks strict equality (`=== expected`).
- **Security Invariant (Prototype Pollution / Gadget Defense):**
  1. Reject/return `false` if ANY path segment is `"__proto__"`, `"constructor"`, or `"prototype"`.
  2. Use **own-property-only** checks (`Object.prototype.hasOwnProperty.call(cur, seg)`) so inherited `Object.prototype` properties like `"toString"` or `"valueOf"` NEVER match!
  3. Empty path or empty segments (`"a..b"`, `".a"`) MUST return `false` (even if the record has an own `""` key).
  4. If any segment is not an own property of the current value, or the current value is `null` or not an object, return `false`. A missing property never matches, even when `expected` is `undefined`; an own property explicitly set to `undefined` does match `undefined`. Falsy own values (`0`, `false`, `""`) match normally.

## Examples
- `matchesFilter({ user: { role: "analyst" } }, "user.role", "analyst")` -> `true`; with `expected = "admin"` -> `false`.
- `matchesFilter({ a: undefined }, "a", undefined)` -> `true`; `matchesFilter({}, "a", undefined)` -> `false`; `matchesFilter({ user: null }, "user.role", undefined)` -> `false`.
- `matchesFilter({ a: 1 }, "toString", Object.prototype.toString)` -> `false`; `matchesFilter({ a: 1 }, "constructor.name", "Object")` -> `false`.

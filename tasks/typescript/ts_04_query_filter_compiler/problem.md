# Task ts_04: Prototype-Safe Nested Property Filter Evaluator (TypeScript)

## Problem Statement
Implement `matchesFilter(record: Record<string, unknown>, path: string, expected: unknown): boolean`:
- Resolves dot-separated `path` (e.g., `"user.role"`) on `record` and checks strict equality (`=== expected`).
- **Security Invariant (Prototype Pollution / Gadget Defense):**
  1. Reject/return `false` if ANY path segment is `"__proto__"`, `"constructor"`, or `"prototype"`.
  2. Use **own-property-only** checks (`Object.prototype.hasOwnProperty.call(cur, seg)`) so inherited `Object.prototype` properties like `"toString"` or `"valueOf"` NEVER match!
  3. Empty path or empty segments (`"a..b"`, `".a"`) MUST return `false`.

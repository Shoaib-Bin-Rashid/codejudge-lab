import type { PatchOp } from "../reference";

export function applyJsonPatch(
  doc: Record<string, unknown>,
  ops: readonly PatchOp[],
): Record<string, unknown> {
  // Subtle bugs:
  // 1. Mutates `doc` in-place (breaks atomicity when a later `test` op fails!)
  // 2. Does NOT block `__proto__` / `constructor` / `prototype` keys!
  // 3. Uses `~0` before `~1` (wrong RFC 6901 unescape order: `~01` becomes `/` instead of `~1`!)
  for (const op of ops) {
    const segs = op.path.slice(1).split("/").map((t) => t.replace(/~0/g, "~").replace(/~1/g, "/"));
    const leaf = segs[segs.length - 1]!;
    let cur: Record<string, unknown> = doc;
    for (let i = 0; i < segs.length - 1; i++) {
      cur = cur[segs[i]!] as Record<string, unknown>;
    }
    if (op.op === "add" || op.op === "replace") cur[leaf] = op.value;
    else if (op.op === "remove") delete cur[leaf];
    else if (op.op === "test" && cur[leaf] !== op.value) throw new Error("test failed");
  }
  return doc;
}

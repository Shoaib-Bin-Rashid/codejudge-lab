import type { PatchOp } from "../reference";

function parsePtr(ptr: string): string[] {
  if (!ptr.startsWith("/") || ptr.length < 2) throw new Error("Bad pointer");
  const segs = ptr.slice(1).split("/").map((p) => p.replace(/~1/g, "/").replace(/~0/g, "~"));
  if (segs.some((s) => s === "__proto__" || s === "constructor" || s === "prototype")) {
    throw new Error("Blocked key");
  }
  return segs;
}

export function applyJsonPatch(
  doc: Record<string, unknown>,
  ops: readonly PatchOp[],
): Record<string, unknown> {
  const work = JSON.parse(JSON.stringify(doc)) as Record<string, unknown>;
  for (const step of ops) {
    const segs = parsePtr(step.path);
    const key = segs[segs.length - 1]!;
    let parent: Record<string, unknown> = work;
    for (let i = 0; i < segs.length - 1; i++) {
      const k = segs[i]!;
      const nxt = Object.hasOwn(parent, k) ? parent[k] : undefined;
      if (!nxt || typeof nxt !== "object" || Array.isArray(nxt)) throw new Error("Invalid parent");
      parent = nxt as Record<string, unknown>;
    }
    if (step.op === "add") {
      parent[key] = JSON.parse(JSON.stringify(step.value));
    } else if (step.op === "replace") {
      if (!Object.hasOwn(parent, key)) throw new Error("Missing key");
      parent[key] = JSON.parse(JSON.stringify(step.value));
    } else if (step.op === "remove") {
      if (!Object.hasOwn(parent, key)) throw new Error("Missing key");
      delete parent[key];
    } else {
      if (!Object.hasOwn(parent, key) || JSON.stringify(parent[key]) !== JSON.stringify(step.value)) {
        throw new Error("Test op failed");
      }
    }
  }
  return work;
}

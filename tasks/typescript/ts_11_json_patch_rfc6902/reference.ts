export type PatchOp =
  | { readonly op: "add"; readonly path: string; readonly value: unknown }
  | { readonly op: "replace"; readonly path: string; readonly value: unknown }
  | { readonly op: "remove"; readonly path: string }
  | { readonly op: "test"; readonly path: string; readonly value: unknown };

const FORBIDDEN = new Set(["__proto__", "constructor", "prototype"]);

function decodePointer(path: string): string[] {
  if (!path.startsWith("/") || path === "/") {
    throw new Error(`Invalid JSON pointer: ${path}`);
  }
  const tokens = path.slice(1).split("/").map((t) => t.replace(/~1/g, "/").replace(/~0/g, "~"));
  for (const tok of tokens) {
    if (FORBIDDEN.has(tok)) {
      throw new Error(`Forbidden prototype path segment: ${tok}`);
    }
  }
  return tokens;
}

function deepEqual(a: unknown, b: unknown): boolean {
  if (a === b) return true;
  if (typeof a !== typeof b || a === null || b === null) return false;
  if (Array.isArray(a) || Array.isArray(b)) {
    if (!Array.isArray(a) || !Array.isArray(b) || a.length !== b.length) return false;
    return a.every((v, idx) => deepEqual(v, b[idx]));
  }
  if (typeof a === "object" && typeof b === "object") {
    const ka = Object.keys(a as Record<string, unknown>);
    const kb = Object.keys(b as Record<string, unknown>);
    if (ka.length !== kb.length) return false;
    return ka.every(
      (k) =>
        Object.prototype.hasOwnProperty.call(b, k) &&
        deepEqual((a as Record<string, unknown>)[k], (b as Record<string, unknown>)[k]),
    );
  }
  return false;
}

export function applyJsonPatch(
  doc: Record<string, unknown>,
  ops: readonly PatchOp[],
): Record<string, unknown> {
  const clone = structuredClone(doc);

  for (const op of ops) {
    const tokens = decodePointer(op.path);
    const parentTokens = tokens.slice(0, -1);
    const leaf = tokens[tokens.length - 1]!;

    let cur: unknown = clone;
    for (const seg of parentTokens) {
      if (typeof cur !== "object" || cur === null || !Object.prototype.hasOwnProperty.call(cur, seg)) {
        throw new Error(`Parent path missing: ${seg}`);
      }
      cur = (cur as Record<string, unknown>)[seg];
    }
    if (typeof cur !== "object" || cur === null || Array.isArray(cur)) {
      throw new Error("Target parent must be an object");
    }
    const target = cur as Record<string, unknown>;

    switch (op.op) {
      case "add":
        target[leaf] = structuredClone(op.value);
        break;
      case "replace":
        if (!Object.prototype.hasOwnProperty.call(target, leaf)) {
          throw new Error(`Cannot replace missing key: ${leaf}`);
        }
        target[leaf] = structuredClone(op.value);
        break;
      case "remove":
        if (!Object.prototype.hasOwnProperty.call(target, leaf)) {
          throw new Error(`Cannot remove missing key: ${leaf}`);
        }
        delete target[leaf];
        break;
      case "test":
        if (!Object.prototype.hasOwnProperty.call(target, leaf) || !deepEqual(target[leaf], op.value)) {
          throw new Error(`Test assertion failed at ${op.path}`);
        }
        break;
    }
  }
  return clone;
}

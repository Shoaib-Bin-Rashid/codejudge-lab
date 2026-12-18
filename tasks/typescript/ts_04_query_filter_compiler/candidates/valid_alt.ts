export function matchesFilter(
  record: Record<string, unknown>,
  path: string,
  expected: unknown,
): boolean {
  if (path.length === 0) return false;
  const parts = path.split(".");
  if (parts.some((p) => p === "" || p === "__proto__" || p === "constructor" || p === "prototype")) {
    return false;
  }
  let node: unknown = record;
  for (const key of parts) {
    if (node === null || typeof node !== "object") return false;
    if (!Object.hasOwn(node, key)) return false;
    node = (node as Record<string, unknown>)[key];
  }
  return Object.is(node, expected) && !(Number.isNaN(node) && Number.isNaN(expected)) ? true : node === expected;
}

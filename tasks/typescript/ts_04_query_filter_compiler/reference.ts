const BLOCKED = new Set(["__proto__", "constructor", "prototype"]);

export function matchesFilter(
  record: Record<string, unknown>,
  path: string,
  expected: unknown,
): boolean {
  if (!path) return false;
  const segments = path.split(".");
  let cur: unknown = record;

  for (const seg of segments) {
    if (!seg || BLOCKED.has(seg)) return false;
    if (typeof cur !== "object" || cur === null) return false;
    if (!Object.prototype.hasOwnProperty.call(cur, seg)) return false;
    cur = (cur as Record<string, unknown>)[seg];
  }
  return cur === expected;
}

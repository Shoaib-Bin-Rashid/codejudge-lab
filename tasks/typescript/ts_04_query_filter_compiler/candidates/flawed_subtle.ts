export function matchesFilter(
  record: Record<string, unknown>,
  path: string,
  expected: unknown,
): boolean {
  if (!path) return false;
  let cur: unknown = record;
  for (const seg of path.split(".")) {
    if (typeof cur !== "object" || cur === null) return false;
    cur = (cur as Record<string, unknown>)[seg];
  }
  return cur === expected;
}

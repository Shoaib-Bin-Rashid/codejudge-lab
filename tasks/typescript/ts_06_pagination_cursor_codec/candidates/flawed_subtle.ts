import type { CursorPayload } from "../reference";

export function encodeCursor(payload: CursorPayload, _secret: string): string {
  // Subtle security bug: base64url encodes payload with NO HMAC integrity signature and ignores sortKey binding!
  return Buffer.from(JSON.stringify(payload), "utf8").toString("base64url");
}

export function decodeCursor(token: string, _secret: string, _expectedSortKey: string): CursorPayload {
  const parsed = JSON.parse(Buffer.from(token, "base64url").toString("utf8")) as CursorPayload;
  if (!parsed || typeof parsed.id !== "string") throw new Error("bad");
  return parsed;
}

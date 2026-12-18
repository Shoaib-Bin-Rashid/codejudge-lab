import { createHmac, timingSafeEqual } from "node:crypto";

export interface CursorPayload {
  readonly id: string;
  readonly sortKey: string;
  readonly sortValue: string;
}

function sign(bodyB64: string, secret: string): string {
  return createHmac("sha256", secret).update(bodyB64).digest("base64url");
}

export function encodeCursor(payload: CursorPayload, secret: string): string {
  if (!secret) throw new Error("Secret required");
  const bodyB64 = Buffer.from(JSON.stringify(payload), "utf8").toString("base64url");
  const sig = sign(bodyB64, secret);
  return `${bodyB64}.${sig}`;
}

export function decodeCursor(token: string, secret: string, expectedSortKey: string): CursorPayload {
  if (!secret) throw new Error("Secret required");
  const parts = token.split(".");
  if (parts.length !== 2 || !parts[0] || !parts[1]) {
    throw new Error("Malformed cursor token");
  }
  const [bodyB64, gotSig] = parts;
  const expectedSig = sign(bodyB64, secret);
  const a = Buffer.from(gotSig, "utf8");
  const b = Buffer.from(expectedSig, "utf8");
  if (a.length !== b.length || !timingSafeEqual(a, b)) {
    throw new Error("Invalid cursor signature");
  }

  let parsed: unknown;
  try {
    parsed = JSON.parse(Buffer.from(bodyB64, "base64url").toString("utf8"));
  } catch {
    throw new Error("Invalid cursor JSON");
  }
  if (typeof parsed !== "object" || parsed === null) throw new Error("Invalid payload");
  const obj = parsed as Record<string, unknown>;
  if (typeof obj["id"] !== "string" || typeof obj["sortKey"] !== "string" || typeof obj["sortValue"] !== "string") {
    throw new Error("Missing cursor fields");
  }
  if (obj["sortKey"] !== expectedSortKey) {
    throw new Error("Cursor sortKey mismatch");
  }
  return { id: obj["id"], sortKey: obj["sortKey"], sortValue: obj["sortValue"] };
}

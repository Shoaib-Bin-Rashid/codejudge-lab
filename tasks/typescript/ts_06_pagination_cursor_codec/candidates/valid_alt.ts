import { createHmac, timingSafeEqual } from "node:crypto";
import type { CursorPayload } from "../reference";

function hmacBytes(data: string, secret: string): Buffer {
  return createHmac("sha256", secret).update(data, "utf8").digest();
}

export function encodeCursor(payload: CursorPayload, secret: string): string {
  if (secret.length === 0) throw new Error("Empty secret");
  const encoded = Buffer.from(JSON.stringify({ id: payload.id, sortKey: payload.sortKey, sortValue: payload.sortValue })).toString("base64url");
  const mac = hmacBytes(encoded, secret).toString("base64url");
  return `${encoded}.${mac}`;
}

export function decodeCursor(token: string, secret: string, expectedSortKey: string): CursorPayload {
  if (secret.length === 0) throw new Error("Empty secret");
  const dot = token.indexOf(".");
  if (dot <= 0 || dot !== token.lastIndexOf(".") || dot === token.length - 1) {
    throw new Error("Bad token format");
  }
  const body = token.slice(0, dot);
  const sigStr = token.slice(dot + 1);
  const got = Buffer.from(sigStr, "base64url");
  const want = hmacBytes(body, secret);
  if (got.length !== want.length || !timingSafeEqual(got, want)) {
    throw new Error("Signature verification failed");
  }
  const obj = JSON.parse(Buffer.from(body, "base64url").toString("utf8")) as Partial<CursorPayload>;
  if (typeof obj.id !== "string" || typeof obj.sortKey !== "string" || typeof obj.sortValue !== "string") {
    throw new Error("Malformed payload");
  }
  if (obj.sortKey !== expectedSortKey) {
    throw new Error("Sort key mismatch");
  }
  return { id: obj.id, sortKey: obj.sortKey, sortValue: obj.sortValue };
}

import { createHmac, timingSafeEqual } from "node:crypto";

export function verifyWebhookSignature(
  payload: string,
  sigHeader: string,
  secret: string,
  nowSec: number,
  toleranceSec: number,
): boolean {
  if (!secret || !sigHeader || toleranceSec < 0) return false;
  let timestamp: number | null = null;
  const v1Sigs: string[] = [];

  for (const part of sigHeader.split(",")) {
    const eq = part.indexOf("=");
    if (eq <= 0) continue;
    const k = part.slice(0, eq).trim();
    const v = part.slice(eq + 1).trim();
    if (k === "t") {
      if (!/^\d+$/.test(v)) return false;
      timestamp = Number(v);
    } else if (k === "v1" && /^[0-9a-fA-F]{64}$/.test(v)) {
      v1Sigs.push(v.toLowerCase());
    }
  }

  if (timestamp === null || v1Sigs.length === 0) return false;
  if (Math.abs(nowSec - timestamp) > toleranceSec) return false;

  const expected = Buffer.from(
    createHmac("sha256", secret).update(`${timestamp}.${payload}`, "utf8").digest("hex"),
    "hex",
  );
  return v1Sigs.some((hex) => {
    const got = Buffer.from(hex, "hex");
    return got.length === expected.length && timingSafeEqual(got, expected);
  });
}

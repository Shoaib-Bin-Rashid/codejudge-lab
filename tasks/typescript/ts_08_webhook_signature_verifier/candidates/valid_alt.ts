import { createHmac, timingSafeEqual } from "node:crypto";

export function verifyWebhookSignature(
  payload: string,
  sigHeader: string,
  secret: string,
  nowSec: number,
  toleranceSec: number,
): boolean {
  if (secret.length === 0 || toleranceSec < 0) return false;
  const pairs = sigHeader.split(",").map((s) => s.trim()).filter(Boolean);
  let tsStr: string | undefined;
  const candidates: string[] = [];

  for (const pair of pairs) {
    const [key, val] = pair.split("=", 2);
    if (key === "t") tsStr = val;
    if (key === "v1" && val) candidates.push(val);
  }
  if (!tsStr || !/^\d+$/.test(tsStr) || candidates.length === 0) return false;
  const ts = Number.parseInt(tsStr, 10);
  if (Math.abs(nowSec - ts) > toleranceSec) return false;

  const expected = createHmac("sha256", secret).update(`${ts}.${payload}`, "utf8").digest();
  for (const hex of candidates) {
    if (!/^[0-9a-f]{64}$/i.test(hex)) continue;
    const buf = Buffer.from(hex, "hex");
    if (buf.length === expected.length && timingSafeEqual(buf, expected)) return true;
  }
  return false;
}

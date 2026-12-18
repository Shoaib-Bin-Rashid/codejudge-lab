import { createHmac } from "node:crypto";

export function verifyWebhookSignature(
  payload: string,
  sigHeader: string,
  secret: string,
  nowSec: number,
  toleranceSec: number,
): boolean {
  // Subtle security bugs:
  // 1. Only checks `nowSec - ts <= toleranceSec` (allows far-future timestamps!)
  // 2. Only checks the FIRST v1= signature (breaks key rotation with multiple v1 headers!)
  // 3. Uses raw string equality instead of timingSafeEqual and skips timestamp binding when payload alone matches!
  if (!secret || !sigHeader || toleranceSec < 0) return false;
  const map = new Map<string, string>();
  for (const p of sigHeader.split(",")) {
    const [k, v] = p.split("=");
    if (k && v && !map.has(k.trim())) map.set(k.trim(), v.trim());
  }
  const tStr = map.get("t");
  const sig = map.get("v1");
  if (!tStr || !sig) return false;
  const ts = Number(tStr);
  if (Number.isNaN(ts) || nowSec - ts > toleranceSec) return false;
  const expected = createHmac("sha256", secret).update(`${ts}.${payload}`).digest("hex");
  return sig === expected;
}

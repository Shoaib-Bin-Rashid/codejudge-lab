import { createHmac } from "node:crypto";

export function verifyWebhookSignature(
  payload: string,
  sigHeader: string,
  secret: string,
  nowSec: number,
  toleranceSec: number,
): boolean {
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

import { isIP } from "node:net";

function ipv4Blocked(addr: string): boolean {
  const octets = addr.split(".").map(Number);
  if (octets.length !== 4 || octets.some((n) => !Number.isInteger(n) || n < 0 || n > 255)) return true;
  const [a, b] = octets as [number, number, number, number];
  return (
    a === 0 ||
    a === 10 ||
    a === 127 ||
    (a === 169 && b === 254) ||
    (a === 172 && b >= 16 && b <= 31) ||
    (a === 192 && b === 168)
  );
}

function ipv6Blocked(raw: string): boolean {
  const ip = raw.toLowerCase();
  if (ip === "::1" || ip === "::") return true;
  if (/^(fc|fd)[0-9a-f]{2}:/.test(ip) || /^fe[89ab][0-9a-f]:/.test(ip)) return true;
  const mappedHex = /^::ffff:([0-9a-f]{1,4}):([0-9a-f]{1,4})$/.exec(ip);
  if (mappedHex) {
    const h = Number.parseInt(mappedHex[1]!, 16);
    const l = Number.parseInt(mappedHex[2]!, 16);
    return ipv4Blocked(`${h >> 8}.${h & 255}.${l >> 8}.${l & 255}`);
  }
  const mappedDot = /^::ffff:(\d+\.\d+\.\d+\.\d+)$/.exec(ip);
  if (mappedDot) return ipv4Blocked(mappedDot[1]!);
  return false;
}

export function isSafeExternalUrl(rawUrl: string): boolean {
  let parsed: URL;
  try {
    parsed = new URL(rawUrl);
  } catch {
    return false;
  }
  if (parsed.protocol !== "https:" && parsed.protocol !== "http:") return false;
  if (parsed.username || parsed.password) return false;

  const h = parsed.hostname.toLowerCase();
  if (h === "localhost" || h.endsWith(".localhost")) return false;
  const bare = h.startsWith("[") && h.endsWith("]") ? h.slice(1, -1) : h;
  const ver = isIP(bare);
  if (ver === 4) return !ipv4Blocked(bare);
  if (ver === 6) return !ipv6Blocked(bare);
  return h.length > 0;
}

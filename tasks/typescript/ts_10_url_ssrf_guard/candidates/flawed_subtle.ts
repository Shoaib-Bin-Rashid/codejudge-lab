export function isSafeExternalUrl(rawUrl: string): boolean {
  // Subtle SSRF bypasses:
  // 1. Only checks string prefixes `127.` / `10.` / `localhost` -> bypassed by IPv4-mapped IPv6 `[::ffff:127.0.0.1]` & `[::ffff:169.254.169.254]`!
  // 2. Forgets to reject embedded credentials (`user:pass@`) and `sub.localhost`!
  let u: URL;
  try {
    u = new URL(rawUrl);
  } catch {
    return false;
  }
  if (u.protocol !== "http:" && u.protocol !== "https:") return false;
  const h = u.hostname.toLowerCase();
  if (h === "localhost" || h === "0.0.0.0" || h === "[::1]") return false;
  if (h.startsWith("127.") || h.startsWith("10.") || h.startsWith("192.168.") || h.startsWith("169.254.")) return false;
  return true;
}

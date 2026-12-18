# Task ts_10: Strict Outbound URL SSRF Validator (TypeScript)

## Problem Statement
Implement `isSafeExternalUrl(rawUrl: string): boolean` returning `true` ONLY when safe for server-side outbound HTTP requests:
1. Must parse cleanly via `new URL(rawUrl)` with protocol strictly `http:` or `https:`.
2. **No Embedded Credentials:** Reject URLs containing `username` or `password` (`http://user:pass@example.com`).
3. **Host Blocklist (Case-Insensitive):** Reject `localhost`, `*.localhost`, `0.0.0.0`, and metadata/internal IPv4 ranges:
   - `127.0.0.0/8` (loopback)
   - `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` (RFC 1918 private)
   - `169.254.0.0/16` (link-local / cloud IMDS `169.254.169.254`)
   - `0.0.0.0/8`
4. **IPv6 & IPv4-Mapped IPv6 Bypass Defense:** Reject `[::1]`, `[::]`, link-local `fe80::/10`, unique-local `fc00::/7` (`fc`/`fd`), AND **IPv4-mapped IPv6 addresses** like `http://[::ffff:127.0.0.1]/` or Node-normalized `http://[::ffff:7f00:1]/` or `http://[::ffff:169.254.169.254]/`!

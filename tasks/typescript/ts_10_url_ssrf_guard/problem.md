# Task ts_10: Strict Outbound URL SSRF Validator (TypeScript)

## Problem Statement
Implement and export (named export) `isSafeExternalUrl(rawUrl: string): boolean` returning `true` ONLY when safe for server-side outbound HTTP requests. It never throws: an unparseable `rawUrl` returns `false`. A URL with a public DNS host name or a public IPv4 literal that passes all rules below returns `true` (any port or path):
1. Must parse cleanly via `new URL(rawUrl)` with protocol strictly `http:` or `https:`.
2. **No Embedded Credentials:** Reject URLs containing `username` or `password` (`http://user:pass@example.com`).
3. **Host Blocklist (Case-Insensitive):** Reject `localhost`, `*.localhost`, `0.0.0.0`, and metadata/internal IPv4 ranges:
   - `127.0.0.0/8` (loopback)
   - `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` (RFC 1918 private)
   - `169.254.0.0/16` (link-local / cloud IMDS `169.254.169.254`)
   - `0.0.0.0/8`
4. **IPv6 & IPv4-Mapped IPv6 Bypass Defense:** Reject `[::1]`, `[::]`, link-local `fe80::/10`, unique-local `fc00::/7` (`fc`/`fd`), AND **IPv4-mapped IPv6 addresses** like `http://[::ffff:127.0.0.1]/` or Node-normalized `http://[::ffff:7f00:1]/` or `http://[::ffff:169.254.169.254]/`! An IPv4-mapped address is rejected when the embedded IPv4 address falls in a blocked IPv4 range. (Note: Node's `URL.hostname` keeps the surrounding `[` `]` for IPv6 literals and lower-cases the host.)

## Examples
- `true`: `"https://api.example.com/v1/items"`, `"https://8.8.8.8/dns"`, `"https://172.32.0.1/ok"` (outside `172.16.0.0/12`).
- `false`: `"file:///etc/passwd"`, `"gopher://127.0.0.1:6379/"`, `"http://127.0.0.1:8080/"`, `"http://172.16.0.5/internal"`, `"http://169.254.169.254/latest/meta-data/"`, `"http://api.localhost:3000/"`, `"https://admin:secret@example.com/"`, `"http://[::1]/"`, `"http://[fe80::1]/"`, `"http://[fd12:3456::1]/"`, `"http://[::ffff:127.0.0.1]/admin"`, `"not a url"`.

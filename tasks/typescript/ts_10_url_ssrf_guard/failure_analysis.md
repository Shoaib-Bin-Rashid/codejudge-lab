# Failure Analysis — ts_10_url_ssrf_guard

## Flawed Candidate Defect (`candidates/flawed_subtle.ts`)
Uses naive string prefix checks that miss `172.16.0.0/12`, IPv6 `fe80::`/`fd00::`, IPv4-mapped IPv6 (`[::ffff:127.0.0.1]`, `[::ffff:169.254.169.254]`), `*.localhost`, and embedded credentials.

## Why Naive Tests Miss It
- Public URLs, `file://`, `127.0.0.1`, `169.254.169.254`, and malformed URL checks pass (`4/8` tests pass).

## Failing Benchmark Tests
- `blocks cloud metadata and RFC 1918 private IPv4` (`172.16.0.5`)
- `blocks IPv4-mapped IPv6 bypasses to loopback and IMDS`
- `blocks embedded credentials and subdomain localhost`
- `blocks IPv6 loopback, link-local, and unique-local`

## Engineering Fix
Decode normalized IPv4-mapped IPv6 (`::ffff:xxxx:xxxx` and dotted forms) back into IPv4 octets, block full CIDR ranges (`172.16..31`, `fc/fd`, `fe80`), and reject non-empty `username`/`password` and `*.localhost`.

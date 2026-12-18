import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_10_url_ssrf_guard", () => {
  it("allows valid public HTTPS/HTTP URLs", () => {
    expect(impl.isSafeExternalUrl("https://api.example.com/v1/items")).toBe(true);
    expect(impl.isSafeExternalUrl("https://8.8.8.8/dns")).toBe(true);
  });

  it("blocks non-HTTP schemes", () => {
    expect(impl.isSafeExternalUrl("file:///etc/passwd")).toBe(false);
    expect(impl.isSafeExternalUrl("gopher://127.0.0.1:6379/")).toBe(false);
  });

  it("blocks cloud metadata and RFC 1918 private IPv4", () => {
    expect(impl.isSafeExternalUrl("http://169.254.169.254/latest/meta-data/")).toBe(false);
    expect(impl.isSafeExternalUrl("http://172.16.0.5/internal")).toBe(false);
    expect(impl.isSafeExternalUrl("http://127.0.0.1:8080/")).toBe(false);
  });

  it("blocks IPv4-mapped IPv6 bypasses to loopback and IMDS", () => {
    expect(impl.isSafeExternalUrl("http://[::ffff:127.0.0.1]/admin")).toBe(false);
    expect(impl.isSafeExternalUrl("http://[::ffff:169.254.169.254]/latest/")).toBe(false);
  });

  it("blocks embedded credentials and subdomain localhost", () => {
    expect(impl.isSafeExternalUrl("https://admin:secret@example.com/")).toBe(false);
    expect(impl.isSafeExternalUrl("http://api.localhost:3000/")).toBe(false);
  });

  it("blocks IPv6 loopback, link-local, and unique-local", () => {
    expect(impl.isSafeExternalUrl("http://[::1]/")).toBe(false);
    expect(impl.isSafeExternalUrl("http://[fe80::1]/")).toBe(false);
    expect(impl.isSafeExternalUrl("http://[fd12:3456::1]/")).toBe(false);
  });

  it("allows public IPv4 outside private 172.16-31 band", () => {
    expect(impl.isSafeExternalUrl("https://172.32.0.1/ok")).toBe(true);
  });

  it("rejects malformed URLs", () => {
    expect(impl.isSafeExternalUrl("not a url")).toBe(false);
  });
});

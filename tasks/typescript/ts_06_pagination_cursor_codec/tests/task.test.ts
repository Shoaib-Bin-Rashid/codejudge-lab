import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_06_pagination_cursor_codec", () => {
  const secret = "super-secret-signing-key";

  it("round-trips valid cursor", () => {
    const p = { id: "row_42", sortKey: "created_at", sortValue: "2026-12-01T00:00:00Z" };
    const tok = impl.encodeCursor(p, secret);
    expect(impl.decodeCursor(tok, secret, "created_at")).toEqual(p);
  });

  it("produces URL-safe token with no +, /, or =", () => {
    const tok = impl.encodeCursor({ id: "abc?+/", sortKey: "k", sortValue: "v====" }, secret);
    expect(tok).not.toMatch(/[+/=]/);
  });

  it("rejects wrong secret", () => {
    const tok = impl.encodeCursor({ id: "1", sortKey: "k", sortValue: "v" }, secret);
    expect(() => impl.decodeCursor(tok, "wrong-secret", "k")).toThrow();
  });

  it("rejects tampered payload", () => {
    const tok = impl.encodeCursor({ id: "1", sortKey: "k", sortValue: "v" }, secret);
    const parts = tok.split(".");
    const forgedBody = Buffer.from(JSON.stringify({ id: "999", sortKey: "k", sortValue: "v" })).toString("base64url");
    const forged = parts.length === 2 ? `${forgedBody}.${parts[1]}` : forgedBody;
    expect(() => impl.decodeCursor(forged, secret, "k")).toThrow();
  });

  it("rejects cursor replayed against a different sortKey", () => {
    const tok = impl.encodeCursor({ id: "1", sortKey: "created_at", sortValue: "100" }, secret);
    expect(() => impl.decodeCursor(tok, secret, "price")).toThrow();
  });

  it("rejects malformed tokens", () => {
    expect(() => impl.decodeCursor("not-a-valid-token", secret, "k")).toThrow();
    expect(() => impl.decodeCursor("a.b.c", secret, "k")).toThrow();
  });

  it("rejects empty secret", () => {
    expect(() => impl.encodeCursor({ id: "1", sortKey: "k", sortValue: "v" }, "")).toThrow();
  });

  it("rejects truncated signature", () => {
    const tok = impl.encodeCursor({ id: "1", sortKey: "k", sortValue: "v" }, secret);
    expect(() => impl.decodeCursor(tok.slice(0, -4), secret, "k")).toThrow();
  });
});

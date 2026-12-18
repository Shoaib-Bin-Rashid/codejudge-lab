import { createHmac } from "node:crypto";
import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

function sign(ts: number, body: string, secret: string): string {
  return createHmac("sha256", secret).update(`${ts}.${body}`, "utf8").digest("hex");
}

describe("ts_08_webhook_signature_verifier", () => {
  const secret = "whsec_test_123";
  const body = '{"event":"invoice.paid"}';

  it("verifies valid fresh webhook", () => {
    const h = `t=1000,v1=${sign(1000, body, secret)}`;
    expect(impl.verifyWebhookSignature(body, h, secret, 1020, 300)).toBe(true);
  });

  it("rejects stale replayed webhook beyond tolerance", () => {
    const h = `t=1000,v1=${sign(1000, body, secret)}`;
    expect(impl.verifyWebhookSignature(body, h, secret, 1301, 300)).toBe(false);
  });

  it("rejects far-future timestamp beyond tolerance", () => {
    const h = `t=2000,v1=${sign(2000, body, secret)}`;
    expect(impl.verifyWebhookSignature(body, h, secret, 1000, 300)).toBe(false);
  });

  it("supports multiple v1 signatures during secret rotation", () => {
    const h = `t=1000,v1=${"0".repeat(64)},v1=${sign(1000, body, secret)}`;
    expect(impl.verifyWebhookSignature(body, h, secret, 1010, 300)).toBe(true);
  });

  it("rejects tampered payload", () => {
    const h = `t=1000,v1=${sign(1000, body, secret)}`;
    expect(impl.verifyWebhookSignature('{"event":"refund"}', h, secret, 1010, 300)).toBe(false);
  });

  it("rejects non-integer timestamp injection like 1000.5", () => {
    const h = `t=1000.5,v1=${createHmac("sha256", secret).update(`1000.5.${body}`).digest("hex")}`;
    expect(impl.verifyWebhookSignature(body, h, secret, 1000, 300)).toBe(false);
  });

  it("rejects wrong secret and empty secret", () => {
    const h = `t=1000,v1=${sign(1000, body, secret)}`;
    expect(impl.verifyWebhookSignature(body, h, "wrong", 1000, 300)).toBe(false);
    expect(impl.verifyWebhookSignature(body, h, "", 1000, 300)).toBe(false);
  });

  it("allows exact tolerance boundary", () => {
    const h = `t=1000,v1=${sign(1000, body, secret)}`;
    expect(impl.verifyWebhookSignature(body, h, secret, 1300, 300)).toBe(true);
  });
});

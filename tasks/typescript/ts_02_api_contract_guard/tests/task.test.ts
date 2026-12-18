import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_02_api_contract_guard", () => {
  it("accepts valid transfer payload", () => {
    const r = impl.parseTransferRequest({ fromAccount: "w1", toAccount: "w2", amountMinor: 5000, currency: "BDT" });
    expect(r).toEqual({ ok: true, value: { fromAccount: "w1", toAccount: "w2", amountMinor: 5000, currency: "BDT" } });
  });

  it("rejects unknown extra fields (mass-assignment protection)", () => {
    const r = impl.parseTransferRequest({
      fromAccount: "w1",
      toAccount: "w2",
      amountMinor: 100,
      currency: "USD",
      role: "admin",
    });
    expect(r.ok).toBe(false);
  });

  it("rejects floating-point minor units", () => {
    const r = impl.parseTransferRequest({ fromAccount: "w1", toAccount: "w2", amountMinor: 10.5, currency: "USD" });
    expect(r.ok).toBe(false);
  });

  it("rejects numeric strings instead of number", () => {
    const r = impl.parseTransferRequest({ fromAccount: "w1", toAccount: "w2", amountMinor: "100", currency: "EUR" });
    expect(r.ok).toBe(false);
  });

  it("rejects self-transfer", () => {
    const r = impl.parseTransferRequest({ fromAccount: "w1", toAccount: " w1 ", amountMinor: 100, currency: "BDT" });
    expect(r.ok).toBe(false);
  });

  it("rejects unsafe integers and zero/negative", () => {
    expect(impl.parseTransferRequest({ fromAccount: "a", toAccount: "b", amountMinor: 0, currency: "BDT" }).ok).toBe(false);
    expect(impl.parseTransferRequest({ fromAccount: "a", toAccount: "b", amountMinor: Number.MAX_SAFE_INTEGER + 2, currency: "BDT" }).ok).toBe(false);
  });

  it("rejects unsupported currency", () => {
    expect(impl.parseTransferRequest({ fromAccount: "a", toAccount: "b", amountMinor: 10, currency: "BTC" }).ok).toBe(false);
  });

  it("rejects null and array inputs", () => {
    expect(impl.parseTransferRequest(null).ok).toBe(false);
    expect(impl.parseTransferRequest([]).ok).toBe(false);
  });
});

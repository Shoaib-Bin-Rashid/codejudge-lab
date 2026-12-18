import { describe, expect, it } from "vitest";
import * as refImpl from "../reference";
import * as altImpl from "../candidates/valid_alt";
import * as flawedImpl from "../candidates/flawed_subtle";

const variant = process.env.CODEJUDGE_IMPL ?? "reference";
const impl = variant === "valid_alt" ? altImpl : variant === "flawed_subtle" ? flawedImpl : refImpl;

describe("ts_05_checkout_state_machine", () => {
  it("completes authorize -> capture -> partial refund -> full refund", () => {
    let s: refImpl.PaymentState = { status: "PENDING", authorizedMinor: 1000 };
    s = impl.transitionPayment(s, { type: "AUTHORIZE" });
    s = impl.transitionPayment(s, { type: "CAPTURE", amountMinor: 800 });
    s = impl.transitionPayment(s, { type: "REFUND", amountMinor: 300 });
    expect(s).toEqual({ status: "CAPTURED", capturedMinor: 800, refundedMinor: 300 });
    s = impl.transitionPayment(s, { type: "REFUND", amountMinor: 500 });
    expect(s).toEqual({ status: "REFUNDED", capturedMinor: 800, refundedMinor: 800 });
  });

  it("blocks cumulative partial over-refund exceeding capturedMinor", () => {
    const s1 = impl.transitionPayment(
      { status: "CAPTURED", capturedMinor: 1000, refundedMinor: 600 },
      { type: "REFUND", amountMinor: 400 },
    );
    expect(s1.status).toBe("REFUNDED");
    expect(() =>
      impl.transitionPayment(
        { status: "CAPTURED", capturedMinor: 1000, refundedMinor: 600 },
        { type: "REFUND", amountMinor: 500 },
      ),
    ).toThrow();
  });

  it("blocks duplicate capture on already captured payment", () => {
    expect(() =>
      impl.transitionPayment({ status: "CAPTURED", capturedMinor: 500, refundedMinor: 0 }, { type: "CAPTURE", amountMinor: 500 }),
    ).toThrow();
  });

  it("blocks voiding a captured payment", () => {
    expect(() =>
      impl.transitionPayment({ status: "CAPTURED", capturedMinor: 500, refundedMinor: 0 }, { type: "VOID" }),
    ).toThrow();
  });

  it("blocks capturing more than authorizedMinor", () => {
    expect(() =>
      impl.transitionPayment({ status: "AUTHORIZED", authorizedMinor: 500 }, { type: "CAPTURE", amountMinor: 501 }),
    ).toThrow();
  });

  it("allows void from PENDING and AUTHORIZED", () => {
    expect(impl.transitionPayment({ status: "PENDING", authorizedMinor: 100 }, { type: "VOID" })).toEqual({ status: "VOIDED" });
    expect(impl.transitionPayment({ status: "AUTHORIZED", authorizedMinor: 100 }, { type: "VOID" })).toEqual({ status: "VOIDED" });
  });

  it("blocks any transition from terminal REFUNDED or VOIDED", () => {
    expect(() => impl.transitionPayment({ status: "VOIDED" }, { type: "AUTHORIZE" })).toThrow();
    expect(() =>
      impl.transitionPayment({ status: "REFUNDED", capturedMinor: 100, refundedMinor: 100 }, { type: "REFUND", amountMinor: 1 }),
    ).toThrow();
  });

  it("rejects non-positive capture/refund amounts", () => {
    expect(() => impl.transitionPayment({ status: "AUTHORIZED", authorizedMinor: 100 }, { type: "CAPTURE", amountMinor: 0 })).toThrow();
    expect(() =>
      impl.transitionPayment({ status: "CAPTURED", capturedMinor: 100, refundedMinor: 0 }, { type: "REFUND", amountMinor: -10 }),
    ).toThrow();
  });
});

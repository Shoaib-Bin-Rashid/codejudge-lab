import type { PaymentEvent, PaymentState } from "../reference";

export function transitionPayment(state: PaymentState, event: PaymentEvent): PaymentState {
  // Subtle financial bugs:
  // 1. Allows REFUND over-refunding when multiple partial refunds sum > capturedMinor (only checks event.amountMinor <= capturedMinor)!
  // 2. Allows VOID on CAPTURED payments!
  if (event.type === "AUTHORIZE" && state.status === "PENDING") {
    return { status: "AUTHORIZED", authorizedMinor: state.authorizedMinor };
  }
  if (event.type === "CAPTURE" && state.status === "AUTHORIZED") {
    if (event.amountMinor <= 0 || event.amountMinor > state.authorizedMinor) throw new Error("bad amt");
    return { status: "CAPTURED", capturedMinor: event.amountMinor, refundedMinor: 0 };
  }
  if (event.type === "REFUND" && state.status === "CAPTURED") {
    if (event.amountMinor <= 0 || event.amountMinor > state.capturedMinor) throw new Error("bad refund");
    const total = state.refundedMinor + event.amountMinor;
    return { status: total >= state.capturedMinor ? "REFUNDED" : "CAPTURED", capturedMinor: state.capturedMinor, refundedMinor: total };
  }
  if (event.type === "VOID" && state.status !== "VOIDED") {
    return { status: "VOIDED" };
  }
  throw new Error("illegal");
}

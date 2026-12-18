import type { PaymentEvent, PaymentState } from "../reference";

export function transitionPayment(state: PaymentState, event: PaymentEvent): PaymentState {
  if (state.status === "PENDING") {
    if (event.type === "AUTHORIZE") return { status: "AUTHORIZED", authorizedMinor: state.authorizedMinor };
    if (event.type === "VOID") return { status: "VOIDED" };
    throw new Error("Illegal transition from PENDING");
  }
  if (state.status === "AUTHORIZED") {
    if (event.type === "VOID") return { status: "VOIDED" };
    if (event.type === "CAPTURE") {
      if (!Number.isSafeInteger(event.amountMinor) || event.amountMinor <= 0 || event.amountMinor > state.authorizedMinor) {
        throw new Error("Invalid capture");
      }
      return { status: "CAPTURED", capturedMinor: event.amountMinor, refundedMinor: 0 };
    }
    throw new Error("Illegal transition from AUTHORIZED");
  }
  if (state.status === "CAPTURED") {
    if (event.type === "REFUND") {
      if (!Number.isSafeInteger(event.amountMinor) || event.amountMinor <= 0) throw new Error("Invalid refund");
      const total = state.refundedMinor + event.amountMinor;
      if (total > state.capturedMinor) throw new Error("Over-refund");
      return total === state.capturedMinor
        ? { status: "REFUNDED", capturedMinor: state.capturedMinor, refundedMinor: total }
        : { status: "CAPTURED", capturedMinor: state.capturedMinor, refundedMinor: total };
    }
    throw new Error("Illegal transition from CAPTURED");
  }
  throw new Error(`Terminal state ${state.status} accepts no events`);
}

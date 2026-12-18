export type PaymentState =
  | { readonly status: "PENDING"; readonly authorizedMinor: number }
  | { readonly status: "AUTHORIZED"; readonly authorizedMinor: number }
  | { readonly status: "CAPTURED"; readonly capturedMinor: number; readonly refundedMinor: number }
  | { readonly status: "REFUNDED"; readonly capturedMinor: number; readonly refundedMinor: number }
  | { readonly status: "VOIDED" };

export type PaymentEvent =
  | { readonly type: "AUTHORIZE" }
  | { readonly type: "CAPTURE"; readonly amountMinor: number }
  | { readonly type: "REFUND"; readonly amountMinor: number }
  | { readonly type: "VOID" };

export function transitionPayment(state: PaymentState, event: PaymentEvent): PaymentState {
  switch (event.type) {
    case "AUTHORIZE": {
      if (state.status !== "PENDING") throw new Error(`Cannot AUTHORIZE from ${state.status}`);
      return { status: "AUTHORIZED", authorizedMinor: state.authorizedMinor };
    }
    case "CAPTURE": {
      if (state.status !== "AUTHORIZED") throw new Error(`Cannot CAPTURE from ${state.status}`);
      if (!Number.isSafeInteger(event.amountMinor) || event.amountMinor <= 0 || event.amountMinor > state.authorizedMinor) {
        throw new Error("Invalid capture amount");
      }
      return { status: "CAPTURED", capturedMinor: event.amountMinor, refundedMinor: 0 };
    }
    case "REFUND": {
      if (state.status !== "CAPTURED") throw new Error(`Cannot REFUND from ${state.status}`);
      if (!Number.isSafeInteger(event.amountMinor) || event.amountMinor <= 0) {
        throw new Error("Invalid refund amount");
      }
      const nextRefunded = state.refundedMinor + event.amountMinor;
      if (nextRefunded > state.capturedMinor) {
        throw new Error("Refund exceeds captured amount");
      }
      if (nextRefunded === state.capturedMinor) {
        return { status: "REFUNDED", capturedMinor: state.capturedMinor, refundedMinor: nextRefunded };
      }
      return { status: "CAPTURED", capturedMinor: state.capturedMinor, refundedMinor: nextRefunded };
    }
    case "VOID": {
      if (state.status !== "PENDING" && state.status !== "AUTHORIZED") {
        throw new Error(`Cannot VOID from ${state.status}`);
      }
      return { status: "VOIDED" };
    }
    default: {
      const _exhaustive: never = event;
      throw new Error(`Unhandled event: ${String(_exhaustive)}`);
    }
  }
}

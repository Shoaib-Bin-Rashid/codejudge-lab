export class EventBus<T> {
  private readonly listeners = new Map<string, Array<(payload: T) => void>>();

  on(event: string, handler: (payload: T) => void): () => void {
    const arr = this.listeners.get(event) ?? [];
    arr.push(handler);
    this.listeners.set(event, arr);
    return () => {
      const idx = arr.indexOf(handler);
      if (idx !== -1) arr.splice(idx, 1);
    };
  }

  emit(event: string, payload: T): Error[] {
    // Subtle bugs:
    // 1. Iterates live array directly -> self-unsubscribe via splice shifts indices and SKIPS the next handler!
    // 2. Does not isolate handler exceptions -> one throw aborts all remaining subscribers!
    const arr = this.listeners.get(event);
    if (!arr) return [];
    for (let i = 0; i < arr.length; i++) {
      arr[i]!(payload);
    }
    return [];
  }

  listenerCount(event: string): number {
    return this.listeners.get(event)?.length ?? 0;
  }
}

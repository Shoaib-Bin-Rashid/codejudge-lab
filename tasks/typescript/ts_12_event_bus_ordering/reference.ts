export class EventBus<T> {
  private readonly listeners = new Map<string, Set<(payload: T) => void>>();

  on(event: string, handler: (payload: T) => void): () => void {
    let set = this.listeners.get(event);
    if (!set) {
      set = new Set();
      this.listeners.set(event, set);
    }
    set.add(handler);
    return () => {
      const cur = this.listeners.get(event);
      if (!cur) return;
      cur.delete(handler);
      if (cur.size === 0) this.listeners.delete(event);
    };
  }

  emit(event: string, payload: T): Error[] {
    const live = this.listeners.get(event);
    if (!live || live.size === 0) return [];
    const snapshot = [...live];
    const errors: Error[] = [];
    for (const fn of snapshot) {
      try {
        fn(payload);
      } catch (err) {
        errors.push(err instanceof Error ? err : new Error(String(err)));
      }
    }
    return errors;
  }

  listenerCount(event: string): number {
    return this.listeners.get(event)?.size ?? 0;
  }
}

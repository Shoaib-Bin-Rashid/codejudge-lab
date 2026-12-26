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

export class EventBus<T> {
  private readonly table = new Map<string, Array<(payload: T) => void>>();

  on(event: string, handler: (payload: T) => void): () => void {
    const arr = this.table.get(event) ?? [];
    if (!arr.includes(handler)) arr.push(handler);
    this.table.set(event, arr);
    let active = true;
    return () => {
      if (!active) return;
      active = false;
      const list = this.table.get(event);
      if (!list) return;
      const idx = list.indexOf(handler);
      if (idx !== -1) list.splice(idx, 1);
      if (list.length === 0) this.table.delete(event);
    };
  }

  emit(event: string, payload: T): Error[] {
    const list = this.table.get(event);
    if (!list) return [];
    const copy = list.slice();
    const errs: Error[] = [];
    for (const h of copy) {
      try {
        h(payload);
      } catch (e) {
        errs.push(e instanceof Error ? e : new Error(String(e)));
      }
    }
    return errs;
  }

  listenerCount(event: string): number {
    return this.table.get(event)?.length ?? 0;
  }
}

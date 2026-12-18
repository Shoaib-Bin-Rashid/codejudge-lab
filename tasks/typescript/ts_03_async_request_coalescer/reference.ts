export class RequestCoalescer {
  private readonly inflight = new Map<string, Promise<unknown>>();

  run<T>(key: string, fetcher: () => Promise<T>): Promise<T> {
    const existing = this.inflight.get(key);
    if (existing !== undefined) {
      return existing as Promise<T>;
    }
    const p = Promise.resolve()
      .then(() => fetcher())
      .finally(() => {
        if (this.inflight.get(key) === p) {
          this.inflight.delete(key);
        }
      });
    this.inflight.set(key, p);
    return p;
  }

  inFlightCount(): number {
    return this.inflight.size;
  }
}

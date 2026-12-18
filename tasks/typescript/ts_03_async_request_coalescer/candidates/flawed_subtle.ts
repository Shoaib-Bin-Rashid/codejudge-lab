export class RequestCoalescer {
  private readonly cache = new Map<string, Promise<unknown>>();

  run<T>(key: string, fetcher: () => Promise<T>): Promise<T> {
    const hit = this.cache.get(key);
    if (hit) return hit as Promise<T>;
    // Subtle bug: only deletes on `.then()` success, NEVER on rejection!
    // One transient error permanently poisons `key` forever!
    const p = fetcher().then((val) => {
      this.cache.delete(key);
      return val;
    });
    this.cache.set(key, p);
    return p;
  }

  inFlightCount(): number {
    return this.cache.size;
  }
}

export class RequestCoalescer {
  private readonly active = new Map<string, Promise<unknown>>();

  run<T>(key: string, fetcher: () => Promise<T>): Promise<T> {
    if (this.active.has(key)) {
      return this.active.get(key) as Promise<T>;
    }
    let promise: Promise<T>;
    try {
      promise = Promise.resolve(fetcher());
    } catch (err) {
      return Promise.reject(err);
    }
    const tracked = promise.then(
      (val) => {
        this.active.delete(key);
        return val;
      },
      (err: unknown) => {
        this.active.delete(key);
        throw err;
      },
    );
    this.active.set(key, tracked);
    return tracked;
  }

  inFlightCount(): number {
    return this.active.size;
  }
}

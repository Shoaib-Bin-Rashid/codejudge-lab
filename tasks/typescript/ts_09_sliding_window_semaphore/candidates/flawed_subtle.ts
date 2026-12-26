export class AsyncSemaphore {
  private permits: number;
  private readonly waiters: Array<() => void> = [];

  constructor(maxPermits: number) {
    if (!Number.isSafeInteger(maxPermits) || maxPermits <= 0) throw new RangeError("bad");
    this.permits = maxPermits;
  }

  acquire(): Promise<() => void> {
    const release = () => {
      const next = this.waiters.pop();
      if (next) next();
      else this.permits += 1;
    };
    if (this.permits > 0) {
      this.permits -= 1;
      return Promise.resolve(release);
    }
    return new Promise((resolve) => {
      this.waiters.push(() => resolve(release));
    });
  }

  available(): number {
    return this.permits;
  }

  waiting(): number {
    return this.waiters.length;
  }
}

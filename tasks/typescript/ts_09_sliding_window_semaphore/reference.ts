export class AsyncSemaphore {
  private readonly maxPermits: number;
  private permits: number;
  private readonly waiters: Array<() => void> = [];

  constructor(maxPermits: number) {
    if (!Number.isSafeInteger(maxPermits) || maxPermits <= 0) {
      throw new RangeError("maxPermits must be a positive safe integer");
    }
    this.maxPermits = maxPermits;
    this.permits = maxPermits;
  }

  private makeRelease(): () => void {
    let released = false;
    return () => {
      if (released) return;
      released = true;
      const next = this.waiters.shift();
      if (next) {
        next();
      } else if (this.permits < this.maxPermits) {
        this.permits += 1;
      }
    };
  }

  acquire(): Promise<() => void> {
    if (this.permits > 0) {
      this.permits -= 1;
      return Promise.resolve(this.makeRelease());
    }
    return new Promise<() => void>((resolve) => {
      this.waiters.push(() => resolve(this.makeRelease()));
    });
  }

  available(): number {
    return this.permits;
  }

  waiting(): number {
    return this.waiters.length;
  }
}

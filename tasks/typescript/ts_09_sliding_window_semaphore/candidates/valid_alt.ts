export class AsyncSemaphore {
  private readonly cap: number;
  private active = 0;
  private readonly queue: Array<(rel: () => void) => void> = [];

  constructor(maxPermits: number) {
    if (!Number.isSafeInteger(maxPermits) || maxPermits < 1) {
      throw new RangeError("Invalid maxPermits");
    }
    this.cap = maxPermits;
  }

  private createGuard(): () => void {
    let done = false;
    return () => {
      if (done) return;
      done = true;
      const waiter = this.queue.shift();
      if (waiter) {
        waiter(this.createGuard());
      } else {
        this.active -= 1;
      }
    };
  }

  acquire(): Promise<() => void> {
    if (this.active < this.cap) {
      this.active += 1;
      return Promise.resolve(this.createGuard());
    }
    return new Promise((resolve) => {
      this.queue.push(resolve);
    });
  }

  available(): number {
    return this.cap - this.active;
  }

  waiting(): number {
    return this.queue.length;
  }
}

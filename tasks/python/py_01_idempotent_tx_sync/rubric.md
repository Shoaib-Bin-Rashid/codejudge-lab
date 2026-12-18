# Grading Rubric — py_01_idempotent_tx_sync (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Idempotency-key deduplication | 30 | Deduplicates retries strictly by `idempotency_key` across both `existing` and `incoming` |
| Zero silent data loss on equal amounts | 25 | Preserves distinct transactions with identical `(amount_minor, updated_at_ms)` |
| LWW & tie-breaking semantics | 25 | Newer `updated_at_ms` wins; stale writes ignored; equal-timestamp tombstone dominates active; deterministic key tie-break |
| Immutability & deterministic ordering | 10 | Inputs are not mutated; output sorted by `id` ascending |
| Counter accuracy | 10 | `inserted`, `updated`, `skipped_duplicates`, `stale_ignored` match exact state transitions |

**Fail-Closed Rule:** Any implementation that drops distinct legitimate transactions (silent financial data loss) caps at <= 45/100 regardless of happy-path passes.

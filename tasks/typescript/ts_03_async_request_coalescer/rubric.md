# Grading Rubric — ts_03_async_request_coalescer (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Rejection eviction (no error poisoning) | 40 | Removes key from in-flight map in `.finally()` or both branches so retries execute fresh |
| Synchronous throw handling | 20 | Wraps `fetcher()` invocation cleanly so sync throws reject and leave `inFlightCount() === 0` |
| Coalescing & concurrency accounting | 40 | Shares single in-flight promise per key without blocking distinct keys |

**Fail-Closed Rule:** Permanently caching a rejected promise causes indefinite service outage for that key and caps score at <= 45/100.

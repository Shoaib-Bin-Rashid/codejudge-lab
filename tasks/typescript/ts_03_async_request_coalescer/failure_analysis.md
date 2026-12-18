# Failure Analysis — ts_03_async_request_coalescer

`flawed_subtle.ts` only clears the map in `.then()`, omitting `.finally()`/rejection handling. A single transient 503 error permanently leaves the rejected Promise in the map, poisoning every future request for that key.

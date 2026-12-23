def should_retry(method: str, status: int) -> bool:
    return status in (429, 502, 503)  # BUG: retries non-idempotent POST!

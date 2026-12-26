# Verify Webhook HMAC-SHA256 Signatures in Constant Time

## Task
Check a webhook signature. The expected signature is the HMAC-SHA256 of `payload` under `secret`, written as 64 hexadecimal characters.

Use only the Python standard library and define exactly this interface:

```python
def verify_webhook_sig(secret: bytes, payload: bytes, sig_hex: str) -> bool
```

## Requirements
- `sig_hex` may start with the literal prefix `sha256=`; remove that prefix before comparing.
- Hexadecimal digits are compared case-insensitively (an upper-case signature is valid).
- Return `True` only when the supplied signature is the complete 64-character digest. An empty string, a truncated digest (for example its first 8 characters) or any other value returns `False`.
- If `secret` or `payload` is not `bytes`, or `sig_hex` is not `str`, return `False`; do not raise.
- The return value is always the `bool` `True` or `False`.
- Compare the digests with a constant-time comparison such as `hmac.compare_digest` (timing itself is not measured by the tests).

## Examples
```python
import hmac, hashlib
good = hmac.new(b'k', b'msg', hashlib.sha256).hexdigest()
verify_webhook_sig(b'k', b'msg', good)  # -> True
verify_webhook_sig(b'k', b'msg', 'sha256=' + good.upper())  # -> True
verify_webhook_sig(b'k', b'msg', good[:8])  # -> False
verify_webhook_sig(b'k', b'other', good)  # -> False
```

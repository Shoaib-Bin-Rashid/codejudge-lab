# Redact Authorization Bearer Tokens in Logs

## Task
Remove bearer tokens from a log line.

Use only the Python standard library and define exactly this interface:

```python
def redact_auth(text: str) -> str
```

## Requirements
- Find every occurrence of `Authorization: Bearer <token>`. The words `Authorization` and `Bearer` match in any letter case; whitespace around the colon is optional; at least one whitespace character separates `Bearer` from the token.
- The token is the following run of non-whitespace characters (inputs use tokens without `,` or `;`). Replace the token with the literal `[REDACTED]` and keep the text before it exactly as written.
- Text that contains no such header is returned unchanged.

## Examples
```python
redact_auth('Authorization: Bearer tok123.abc')  # -> 'Authorization: Bearer [REDACTED]'
redact_auth('authorization: bearer xyz')  # -> 'authorization: bearer [REDACTED]'
redact_auth('GET /health 200')  # -> 'GET /health 200'
```

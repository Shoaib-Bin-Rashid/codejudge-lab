# Privacy-Preserving Email Masker

## Task
Mask the local part of an e-mail address for display in logs.

Use only the Python standard library and define exactly this interface:

```python
def mask_email(addr: str) -> str
```

## Requirements
- A valid address has exactly one `@`, a non-empty local part before it and a domain after it that contains at least one `.`. Anything else raises `ValueError`.
- If the local part has more than one character, the result is its first character followed by exactly three asterisks (`***`), regardless of its length.
- If the local part is a single character, it is replaced by one asterisk (`*`) so that it is not revealed.
- The result is the masked local part, `@`, and the domain converted to lower case.

## Examples
```python
mask_email('alice@example.com')  # -> 'a***@example.com'
mask_email('a@example.com')  # -> '*@example.com'
mask_email('Bob@Site.ORG')  # -> 'B***@site.org'
mask_email('not-an-email')  # raises ValueError
```

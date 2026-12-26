# Failure Analysis — py_59_mask_email

## Defect in `candidates/flawed_subtle.py`
The first character of the local part is always shown, so a one-character local part is revealed in full (`a***@...`). The domain is not lower-cased, and input validation is left to an accidental unpacking error.

## Exposing Input
- `mask_email('a@example.com')`: reference `'*@example.com'`, flawed solution `'a***@example.com'`.
- `mask_email('Bob@Site.ORG')`: reference `'B***@site.org'`, flawed solution `'B***@Site.ORG'`.

## Failing Benchmark Tests
- `test_single_char_masked`

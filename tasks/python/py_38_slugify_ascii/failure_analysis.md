# Failure Analysis — py_38_slugify_ascii

## Defect in `candidates/flawed_subtle.py`
Only spaces are replaced, one for one. Punctuation and accented characters stay in the slug, runs of spaces become runs of dashes, and leading or trailing dashes are not removed.

## Exposing Input
- `slugify('  Hello,   World!! ')`: reference `'hello-world'`, flawed solution `'--hello,---world!!-'`.

## Failing Benchmark Tests
- `test_punct_collapse`
- `test_unicode_fold`

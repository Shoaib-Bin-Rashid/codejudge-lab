# Failure Analysis — py_34_stable_dedupe_order

## Defect in `candidates/flawed_subtle.py`
The dict comprehension `{key_fn(x): x for x in items}` overwrites the value on every duplicate, so the last item per key is kept instead of the first.

## Exposing Input
- `dedupe_by(['Foo', 'foo'], str.lower)`: reference `['Foo']`, flawed solution `['foo']`.

## Failing Benchmark Tests
- `test_keeps_first_obj`
- `test_case_key`

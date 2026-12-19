1. Two `MultiTypeData` instances with identical payload, `encoding`, and `show_hex` satisfy `a == b` and `not (a != b)`.
2. Two `MultiTypeData` instances with identical bytes but different `encoding` or `show_hex` satisfy `not (a == b)` AND `a != b`.
3. Comparing `MultiTypeData(b'abc') == b'abc'` evaluates consistently with `!=`.

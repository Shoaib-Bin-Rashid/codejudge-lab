# Failure Analysis — cpp_02_fixed_point_money

`flawed_subtle.hpp` relies on `std::llround(double)` which rounds `5/2` to `3` instead of `2` (half-away-from-zero instead of half-to-even) and silently corrupts integers above `2^53`, while also relying on UB signed wrap-around and missing `INT64_MIN * -1`.

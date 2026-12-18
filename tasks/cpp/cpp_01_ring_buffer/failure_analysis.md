# Failure Analysis — cpp_01_ring_buffer

`flawed_subtle.hpp` omits advancing `head_` when `push_overwrite` overwrites an occupied slot (leaving `head_` pointing at the newly written element instead of the second-oldest element) and miscomputes wrapped indices in `at()`.

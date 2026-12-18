# Failure Analysis — cpp_04_lru_evictor

`flawed_subtle.hpp` omits splicing the updated node to the front in `put()`, causing recently updated keys to be evicted early, and forgets to remove the node from `items_` in `erase()`, causing permanent capacity leakage.

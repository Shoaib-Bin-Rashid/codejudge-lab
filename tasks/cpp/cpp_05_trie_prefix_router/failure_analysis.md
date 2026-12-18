# Failure Analysis — cpp_05_trie_prefix_router

`flawed_subtle.hpp` uses raw string prefix matching (`path.rfind(prefix, 0) == 0`), allowing `/admin-public` to match `/admin` and `/api-admin/delete` to match `/api` — a classic reverse-proxy/auth-middleware path confusion vulnerability.

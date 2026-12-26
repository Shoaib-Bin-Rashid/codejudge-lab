# Task cpp_05: Segment-Aware Longest-Prefix HTTP Router (C++17)

## Problem Statement
Implement `class PrefixRouter` (header-only, global namespace, default-constructible):
- `void add_route(const std::string& prefix, const std::string& handler)`: registers a normalized route prefix (inputs always start with `'/'`; a trailing slash is stripped except for `"/"`). Registering the same normalized prefix again replaces its handler.
- `std::string match(const std::string& path) const`: returns the handler for the **longest matching route prefix**, or `""` if none matches (including when `path` is empty or does not start with `'/'`). The path is normalized the same way before matching, so `"/admin/"` matches route `"/admin"`.
- **Segment Boundary Rule:** Route `"/api"` matches `"/api"` and `"/api/v1/users"`, but MUST NOT match `"/apiv2"` or `"/api-admin"`. Root `"/"` matches any path starting with `'/'` and is the shortest possible match, so it is returned only when no longer route matches.

## Example
Routes `"/" -> "root"`, `"/api" -> "api_base"`, `"/api/v1/users" -> "users_v1"`: `match("/api/v1/users/42")` -> `"users_v1"`, `match("/api/v2/items")` -> `"api_base"`, `match("/apiv2")` -> `"root"`. With only `"/admin" -> "admin_panel"` registered: `match("/admin-public")` -> `""`, `match("/admin/")` -> `"admin_panel"`.

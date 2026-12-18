# Task cpp_05: Segment-Aware Longest-Prefix HTTP Router (C++17)

## Problem Statement
Implement `class PrefixRouter`:
- `void add_route(const std::string& prefix, const std::string& handler)`: registers a normalized route prefix (must start with `'/'`, trailing slash stripped except for `"/"`).
- `std::string match(const std::string& path) const`: returns the handler for the **longest matching route prefix**, or `""` if none matches.
- **Segment Boundary Rule:** Route `"/api"` matches `"/api"` and `"/api/v1/users"`, but MUST NOT match `"/apiv2"` or `"/api-admin"`. Root `"/"` matches any path starting with `'/'`.

#pragma once
#include <cstdint>
#include <vector>

struct Rule {
    bool is_allow;
    uint32_t mask;
};

inline uint32_t resolve_permissions(const std::vector<Rule>& rules, uint32_t tenant_ceiling_mask) {
    uint32_t allow_union = 0;
    uint32_t deny_union = 0;
    for (const auto& r : rules) {
        if (r.is_allow) allow_union |= r.mask;
        else deny_union |= r.mask;
    }
    return (allow_union & ~deny_union) & tenant_ceiling_mask;
}

inline bool has_all(uint32_t effective, uint32_t required) {
    return (effective & required) == required;
}

#pragma once
#include <cstdint>
#include <vector>

struct Rule {
    bool is_allow;
    uint32_t mask;
};

inline uint32_t resolve_permissions(const std::vector<Rule>& rules, uint32_t tenant_ceiling_mask) {
    uint32_t granted = 0;
    for (const auto& r : rules) {
        if (r.is_allow) granted |= (r.mask & tenant_ceiling_mask);
    }
    for (const auto& r : rules) {
        if (!r.is_allow) granted &= ~r.mask;
    }
    return granted;
}

inline bool has_all(uint32_t effective, uint32_t required) {
    return (~effective & required) == 0;
}

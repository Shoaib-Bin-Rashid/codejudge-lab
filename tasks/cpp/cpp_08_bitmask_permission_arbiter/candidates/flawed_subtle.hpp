#pragma once
#include <cstdint>
#include <vector>

struct Rule {
    bool is_allow;
    uint32_t mask;
};

inline uint32_t resolve_permissions(const std::vector<Rule>& rules, uint32_t tenant_ceiling_mask) {
    uint32_t eff = 0;
    for (const auto& r : rules) {
        if (r.is_allow) eff |= r.mask;
        else eff &= ~r.mask;
    }
    return eff & tenant_ceiling_mask;
}

inline bool has_all(uint32_t effective, uint32_t required) {
    return required == 0 || (effective & required) != 0;
}

#pragma once
#include <cstdint>
#include <vector>

struct Rule {
    bool is_allow;
    uint32_t mask;
};

inline uint32_t resolve_permissions(const std::vector<Rule>& rules, uint32_t tenant_ceiling_mask) {
    // Subtle IAM security bug: evaluates rules sequentially so a later ALLOW resurrects a DENIED bit!
    uint32_t eff = 0;
    for (const auto& r : rules) {
        if (r.is_allow) eff |= r.mask;
        else eff &= ~r.mask;
    }
    return eff & tenant_ceiling_mask;
}

inline bool has_all(uint32_t effective, uint32_t required) {
    // Subtle bug 2: checks ANY bit overlap instead of ALL required bits!
    return required == 0 || (effective & required) != 0;
}

#pragma once
#include <string>
#include <utility>
#include <vector>

class PrefixRouter {
public:
    void add_route(const std::string& prefix, const std::string& handler) {
        routes_.emplace_back(prefix, handler);
    }

    std::string match(const std::string& path) const {
        // Subtle security/routing bug: raw character-prefix match without checking '/' segment boundary!
        // "/api" wrongly matches "/apiv2" and "/api-admin"!
        std::string best;
        std::size_t best_len = 0;
        for (const auto& kv : routes_) {
            if (path.rfind(kv.first, 0) == 0 && kv.first.size() >= best_len) {
                best_len = kv.first.size();
                best = kv.second;
            }
        }
        return best;
    }

private:
    std::vector<std::pair<std::string, std::string>> routes_;
};

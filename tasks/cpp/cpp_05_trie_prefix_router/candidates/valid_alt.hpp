#pragma once
#include <string>
#include <utility>
#include <vector>

class PrefixRouter {
public:
    void add_route(const std::string& prefix, const std::string& handler) {
        std::string norm = normalize(prefix);
        for (auto& kv : routes_) {
            if (kv.first == norm) {
                kv.second = handler;
                return;
            }
        }
        routes_.emplace_back(norm, handler);
    }

    std::string match(const std::string& path) const {
        if (path.empty() || path[0] != '/') return "";
        std::string norm = normalize(path);
        std::string best;
        std::size_t best_len = 0;
        bool found = false;
        for (const auto& kv : routes_) {
            const auto& p = kv.first;
            bool ok = false;
            if (p == "/") {
                ok = true;
            } else if (norm == p) {
                ok = true;
            } else if (norm.size() > p.size() && norm.compare(0, p.size(), p) == 0 && norm[p.size()] == '/') {
                ok = true;
            }
            if (ok && (!found || p.size() > best_len)) {
                found = true;
                best_len = p.size();
                best = kv.second;
            }
        }
        return best;
    }

private:
    std::vector<std::pair<std::string, std::string>> routes_;

    static std::string normalize(const std::string& s) {
        std::string out;
        for (char c : s) {
            if (c == '/' && !out.empty() && out.back() == '/') continue;
            out.push_back(c);
        }
        if (out.size() > 1 && out.back() == '/') out.pop_back();
        return out.empty() ? "/" : out;
    }
};

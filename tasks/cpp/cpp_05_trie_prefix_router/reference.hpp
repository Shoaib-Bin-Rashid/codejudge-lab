#pragma once
#include <memory>
#include <string>
#include <unordered_map>
#include <vector>

class PrefixRouter {
public:
    void add_route(const std::string& prefix, const std::string& handler) {
        auto segs = split_segments(prefix);
        Node* cur = &root_;
        for (const auto& s : segs) {
            auto& nxt = cur->children[s];
            if (!nxt) nxt = std::make_unique<Node>();
            cur = nxt.get();
        }
        cur->has_handler = true;
        cur->handler = handler;
    }

    std::string match(const std::string& path) const {
        if (path.empty() || path[0] != '/') return "";
        auto segs = split_segments(path);
        const Node* cur = &root_;
        std::string best = cur->has_handler ? cur->handler : "";
        for (const auto& s : segs) {
            auto it = cur->children.find(s);
            if (it == cur->children.end()) break;
            cur = it->second.get();
            if (cur->has_handler) best = cur->handler;
        }
        return best;
    }

private:
    struct Node {
        bool has_handler = false;
        std::string handler;
        std::unordered_map<std::string, std::unique_ptr<Node>> children;
    };
    Node root_;

    static std::vector<std::string> split_segments(const std::string& p) {
        std::vector<std::string> res;
        std::size_t i = 0;
        while (i < p.size()) {
            while (i < p.size() && p[i] == '/') ++i;
            std::size_t start = i;
            while (i < p.size() && p[i] != '/') ++i;
            if (i > start) res.emplace_back(p.substr(start, i - start));
        }
        return res;
    }
};

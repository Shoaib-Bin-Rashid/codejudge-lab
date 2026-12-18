#pragma once
#include <cctype>
#include <map>
#include <stdexcept>
#include <string>

inline std::map<std::string, std::map<std::string, std::string>> parse_ini(const std::string& input) {
    auto trim = [](std::string s) {
        while (!s.empty() && std::isspace(static_cast<unsigned char>(s.front()))) s.erase(s.begin());
        while (!s.empty() && std::isspace(static_cast<unsigned char>(s.back()))) s.pop_back();
        return s;
    };

    std::map<std::string, std::map<std::string, std::string>> cfg;
    std::string cur_sec;
    std::size_t pos = 0;

    while (pos <= input.size()) {
        std::size_t nl = input.find('\n', pos);
        std::string raw = (nl == std::string::npos) ? input.substr(pos) : input.substr(pos, nl - pos);
        pos = (nl == std::string::npos) ? input.size() + 1 : nl + 1;

        if (!raw.empty() && raw.back() == '\r') raw.pop_back();
        std::string line = trim(raw);
        if (line.empty() || line[0] == '#' || line[0] == ';') continue;

        if (line[0] == '[') {
            auto rb = line.find(']');
            if (rb == std::string::npos) throw std::runtime_error("bad section");
            std::string after = trim(line.substr(rb + 1));
            if (!after.empty() && after[0] != '#' && after[0] != ';') throw std::runtime_error("extra after section");
            cur_sec = trim(line.substr(1, rb - 1));
            if (cur_sec.empty()) throw std::runtime_error("empty section");
            continue;
        }

        auto eq = line.find('=');
        if (eq == std::string::npos) throw std::runtime_error("no equals");
        std::string k = trim(line.substr(0, eq));
        if (k.empty()) throw std::runtime_error("empty key");
        std::string rhs = trim(line.substr(eq + 1));

        std::string v;
        if (!rhs.empty() && rhs[0] == '"') {
            std::size_t idx = 1;
            bool ok = false;
            while (idx < rhs.size()) {
                char ch = rhs[idx++];
                if (ch == '\\') {
                    if (idx >= rhs.size()) throw std::runtime_error("dangling escape");
                    v.push_back(rhs[idx++]);
                } else if (ch == '"') {
                    ok = true;
                    break;
                } else {
                    v.push_back(ch);
                }
            }
            if (!ok) throw std::runtime_error("unterminated quote");
            std::string rem = trim(rhs.substr(idx));
            if (!rem.empty() && rem[0] != '#' && rem[0] != ';') throw std::runtime_error("trailing tokens");
        } else {
            for (std::size_t i = 0; i < rhs.size(); ++i) {
                if (rhs[i] == '#' || rhs[i] == ';') break;
                v.push_back(rhs[i]);
            }
            v = trim(v);
        }
        cfg[cur_sec][k] = v;
    }
    return cfg;
}

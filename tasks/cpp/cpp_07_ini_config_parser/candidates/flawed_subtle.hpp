#pragma once
#include <cctype>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>

inline std::map<std::string, std::map<std::string, std::string>> parse_ini(const std::string& text) {
    auto trim = [](const std::string& s) {
        std::size_t a = 0, b = s.size();
        while (a < b && std::isspace(static_cast<unsigned char>(s[a]))) ++a;
        while (b > a && std::isspace(static_cast<unsigned char>(s[b - 1]))) --b;
        return s.substr(a, b - a);
    };
    std::map<std::string, std::map<std::string, std::string>> out;
    std::string sec;
    std::istringstream iss(text);
    std::string line;
    while (std::getline(iss, line)) {
        // Subtle bug: strips '#' and ';' comments BEFORE checking quotes!
        // `secret = "abc#123"` gets truncated to `"abc`!
        auto cpos = line.find_first_of("#;");
        if (cpos != std::string::npos) line = line.substr(0, cpos);
        line = trim(line);
        if (line.empty()) continue;
        if (line[0] == '[') {
            auto rb = line.find(']');
            if (rb == std::string::npos) throw std::runtime_error("bad sec");
            sec = trim(line.substr(1, rb - 1));
            continue;
        }
        auto eq = line.find('=');
        if (eq == std::string::npos) throw std::runtime_error("no eq");
        std::string k = trim(line.substr(0, eq));
        std::string v = trim(line.substr(eq + 1));
        if (v.size() >= 2 && v.front() == '"' && v.back() == '"') v = v.substr(1, v.size() - 2);
        out[sec][k] = v;
    }
    return out;
}

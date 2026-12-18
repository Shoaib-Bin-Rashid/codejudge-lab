#pragma once
#include <cctype>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>

inline std::string trim_ws(const std::string& s) {
    std::size_t a = 0;
    while (a < s.size() && std::isspace(static_cast<unsigned char>(s[a]))) ++a;
    std::size_t b = s.size();
    while (b > a && std::isspace(static_cast<unsigned char>(s[b - 1]))) --b;
    return s.substr(a, b - a);
}

inline std::map<std::string, std::map<std::string, std::string>> parse_ini(const std::string& text) {
    std::map<std::string, std::map<std::string, std::string>> out;
    std::string section;
    std::istringstream iss(text);
    std::string raw;

    while (std::getline(iss, raw)) {
        if (!raw.empty() && raw.back() == '\r') raw.pop_back();
        std::string line = trim_ws(raw);
        if (line.empty() || line[0] == '#' || line[0] == ';') continue;

        if (line[0] == '[') {
            auto close = line.find(']');
            if (close == std::string::npos) throw std::runtime_error("unclosed section");
            std::string rest = trim_ws(line.substr(close + 1));
            if (!rest.empty() && rest[0] != '#' && rest[0] != ';') {
                throw std::runtime_error("trailing garbage after section");
            }
            section = trim_ws(line.substr(1, close - 1));
            if (section.empty()) throw std::runtime_error("empty section");
            continue;
        }

        auto eq = line.find('=');
        if (eq == std::string::npos) throw std::runtime_error("missing '='");
        std::string key = trim_ws(line.substr(0, eq));
        if (key.empty()) throw std::runtime_error("empty key");
        std::string val_raw = trim_ws(line.substr(eq + 1));

        std::string value;
        if (!val_raw.empty() && val_raw[0] == '"') {
            bool closed = false;
            std::size_t i = 1;
            for (; i < val_raw.size(); ++i) {
                if (val_raw[i] == '\\' && i + 1 < val_raw.size()) {
                    value.push_back(val_raw[++i]);
                } else if (val_raw[i] == '"') {
                    closed = true;
                    ++i;
                    break;
                } else {
                    value.push_back(val_raw[i]);
                }
            }
            if (!closed) throw std::runtime_error("unclosed quote");
            std::string tail = trim_ws(val_raw.substr(i));
            if (!tail.empty() && tail[0] != '#' && tail[0] != ';') {
                throw std::runtime_error("garbage after closing quote");
            }
        } else {
            std::size_t cut = val_raw.find_first_of("#;");
            value = trim_ws(cut == std::string::npos ? val_raw : val_raw.substr(0, cut));
        }

        out[section][key] = value;
    }
    return out;
}

# Failure Analysis — cpp_07_ini_config_parser

`flawed_subtle.hpp` strips `#` and `;` naively across the entire line before lexical parsing, silently truncating passwords/URLs inside double quotes (`"p@ss#word;123"` becomes `"p@ss`) and failing to reject unclosed quotes or trailing garbage.

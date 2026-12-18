# Failure Analysis — cpp_03_dns_label_parser

`flawed_subtle.hpp` returns a partial string instead of throwing on pointer cycles or missing null terminators, and fails to reject reserved RFC 1035 label header bits (`0x40`/`0x80`) or >253-byte names.

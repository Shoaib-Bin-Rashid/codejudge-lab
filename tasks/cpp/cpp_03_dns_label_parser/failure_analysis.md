# Failure Analysis — cpp_03_dns_label_parser

## Flawed Candidate Defect (`candidates/flawed_subtle.hpp`)
Caps the parsing loop at 1,000 steps and silently returns the partial `out` string on pointer cycles or missing terminators instead of throwing `std::runtime_error`, and ignores reserved bits (`0x40`/`0x80`) and the 253-character RFC 1035 ceiling.

## Why Naive Tests Miss It
- Normal domain names, valid compression pointers, root queries, and basic bounds errors pass (`4/8` checks pass).

## Failing Benchmark Tests
- `self_loop_rejected`
- `mutual_cycle_rejected`
- `missing_terminator_rejected`
- `exceeds_253_rejected`

The reserved-bits check `reserved_bits_rejected` passes for this candidate even though reserved bits are not validated: its input `{0x41, 'a', 0}` is rejected as a truncated label instead.

## Engineering Fix
Track visited packet offsets in a `std::vector<bool>` (or `std::unordered_set<size_t>`), throw immediately on revisit, reject `(len & 0xC0)` values other than `0x00`/`0xC0`, and enforce `out.size() <= 253`.

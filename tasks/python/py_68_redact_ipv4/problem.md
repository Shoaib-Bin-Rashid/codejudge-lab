# Log IPv4 Masker (Preserve Subnet Prefix)

## Task
Mask the host part of every IPv4 address in a log line while keeping the first three octets.

Use only the Python standard library and define exactly this interface:

```python
def mask_ipv4_logs(line: str) -> str
```

## Requirements
- An address is four groups of one to three digits separated by dots, delimited by word boundaries.
- Replace the last group of every address with the literal `xxx`. All addresses in the line are masked.
- Text with fewer than four dotted groups, such as the version string `v1.2.3`, is left unchanged, as is a line without addresses.

## Examples
```python
mask_ipv4_logs('from 10.20.30.40')  # -> 'from 10.20.30.xxx'
mask_ipv4_logs('1.2.3.4 -> 5.6.7.8')  # -> '1.2.3.xxx -> 5.6.7.xxx'
mask_ipv4_logs('v1.2.3')  # -> 'v1.2.3'
```

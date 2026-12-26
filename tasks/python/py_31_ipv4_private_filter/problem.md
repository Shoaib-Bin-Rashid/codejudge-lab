# Reject Private/Loopback IPv4 SSRF Targets

## Task
Decide whether a string is a publicly routable IPv4 address (a check used before making an outbound request on a user's behalf).

Use only the Python standard library and define exactly this interface:

```python
def is_public_ipv4(ip: str) -> bool
```

## Requirements
- Return `True` only for a syntactically valid dotted-quad IPv4 address that is globally routable, for example `8.8.8.8`.
- Return `False` for addresses in at least these ranges: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` (private), `127.0.0.0/8` (loopback), `169.254.0.0/16` (link-local, includes the cloud metadata address `169.254.169.254`), `0.0.0.0`, `224.0.0.0/4` (multicast) and `240.0.0.0/4` (reserved).
- Return `False` for anything that is not a valid IPv4 address; do not raise.
- The return value is the `bool` `True` or `False`.

## Examples
```python
is_public_ipv4('8.8.8.8')  # -> True
is_public_ipv4('172.16.0.5')  # -> False
is_public_ipv4('169.254.169.254')  # -> False
is_public_ipv4('not-an-ip')  # -> False
```

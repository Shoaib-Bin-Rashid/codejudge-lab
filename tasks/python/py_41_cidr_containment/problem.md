# IPv4 CIDR Containment Checker

## Task
Check whether an IPv4 address belongs to at least one network in a list of CIDR blocks.

Use only the Python standard library and define exactly this interface:

```python
def ip_in_cidrs(ip: str, cidrs: list[str]) -> bool
```

## Requirements
- Return `True` if `ip` is inside any of the networks, comparing network bits according to each prefix length (not the text of the address).
- A CIDR entry may have host bits set, for example `10.0.1.1/32`; it denotes the network obtained by masking.
- Return `False` if `ip` is not a valid IPv4 address (for example `999.0.0.1`); do not raise.
- An empty `cidrs` list returns `False`. The return value is the `bool` `True` or `False`.

## Examples
```python
ip_in_cidrs('10.0.1.5', ['10.0.1.0/24'])  # -> True
ip_in_cidrs('10.0.1.200', ['10.0.1.0/25'])  # -> False
ip_in_cidrs('10.0.1.2', ['10.0.1.1/32'])  # -> False
ip_in_cidrs('999.0.0.1', ['0.0.0.0/0'])  # -> False
```

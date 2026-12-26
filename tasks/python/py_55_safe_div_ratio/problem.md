# Safe Division Ratio with Zero Handling

## Task
Divide two numbers and fall back to `default` whenever the result would not be a finite number.

Use only the Python standard library and define exactly this interface:

```python
def safe_ratio(num: float, den: float, default: float = 0.0) -> float
```

## Requirements
- Return `default` if `den` is zero.
- Return `default` if `num` or `den` is NaN or positive/negative infinity.
- Return `default` if the quotient itself is not finite.
- Otherwise return `num / den`.

## Examples
```python
safe_ratio(10, 4)  # -> 2.5
safe_ratio(10, 0, -1.0)  # -> -1.0
safe_ratio(float('nan'), 2, -1.0)  # -> -1.0
safe_ratio(1, float('inf'), -1.0)  # -> -1.0
```

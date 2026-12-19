def to_hex_preview(data: bytes) -> str:
    return ' '.join(f'{b:02x}' for b in data)

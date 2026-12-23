def zip_row(headers: list[str], values: list[str]) -> dict[str, str]:
    return dict(zip(headers, values))  # BUG: silently drops extra cols & overwrites dups!

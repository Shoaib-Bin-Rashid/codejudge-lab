def wallet_balance_minor(entries: list[dict]) -> int:
    return sum(e['amount_minor'] for e in entries if not e.get('deleted', False))

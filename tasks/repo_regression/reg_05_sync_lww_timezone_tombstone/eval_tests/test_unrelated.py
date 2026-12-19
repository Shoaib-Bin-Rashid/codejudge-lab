from sync_pkg.ledger import wallet_balance_minor

def test_wallet_balance_ignores_deleted():
    rows = [{'amount_minor': 1000, 'deleted': False}, {'amount_minor': -250, 'deleted': False}, {'amount_minor': -500, 'deleted': True}]
    assert wallet_balance_minor(rows) == 750

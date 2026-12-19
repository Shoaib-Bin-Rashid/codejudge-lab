from __future__ import annotations

def uses_index(plan_text: str, table: str, index_name: str) -> bool:
    # BUG: fails on SQLite 'SEARCH <table> USING COVERING INDEX <index>'
    return f'SEARCH {table} USING INDEX {index_name}' in plan_text

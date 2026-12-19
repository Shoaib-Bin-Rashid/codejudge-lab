import sqlite3

def explain_plan(sql_setup: str, query: str) -> str:
    conn = sqlite3.connect(':memory:')
    conn.executescript(sql_setup)
    rows = conn.execute('EXPLAIN QUERY PLAN ' + query).fetchall()
    conn.close()
    return '\n'.join(str(r[-1]) for r in rows)

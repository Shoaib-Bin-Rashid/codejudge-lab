from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
redact_auth = _mod.redact_auth
def test_clean(): assert redact_auth('GET /health 200') == 'GET /health 200'
def test_exact(): assert '[REDACTED]' in redact_auth('Authorization: Bearer secret')
def test_empty(): assert redact_auth('') == ''
def test_other(): assert redact_auth('X-Req: 1') == 'X-Req: 1'
def test_dynamic_token(): assert 'tok123' not in redact_auth('Authorization: Bearer tok123.abc')
def test_lowercase_header(): assert 'xyz' not in redact_auth('authorization: bearer xyz')

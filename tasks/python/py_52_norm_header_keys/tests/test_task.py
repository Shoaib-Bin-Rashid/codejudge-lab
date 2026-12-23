from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
get_header = _mod.get_header
def test_exact(): assert get_header({'Host': 'a'}, 'Host') == 'a'
def test_miss(): assert get_header({'Host': 'a'}, 'X') is None
def test_empty(): assert get_header({}, 'Host') is None
def test_val(): assert get_header({'A': '1'}, 'A') == '1'
def test_case_fold(): assert get_header({'Content-Type': 'json'}, 'content-type') == 'json'
def test_trim(): assert get_header({'X-Key ': 'v'}, ' x-key') == 'v'

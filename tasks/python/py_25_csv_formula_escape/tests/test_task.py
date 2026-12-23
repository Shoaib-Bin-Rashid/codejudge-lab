from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
sanitize_csv_cell = _mod.sanitize_csv_cell
def test_plain_text(): assert sanitize_csv_cell("Alice") == "Alice"
def test_equals(): assert sanitize_csv_cell("=CMD()") == "'=CMD()"
def test_plus(): assert sanitize_csv_cell("+1+1") == "'+1+1"
def test_none(): assert sanitize_csv_cell(None) == ""
def test_leading_space_formula(): assert sanitize_csv_cell("  =1+1").startswith("'")
def test_leading_tab(): assert sanitize_csv_cell("\t=HYPERLINK()").startswith("'")

import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
serialize_safe_csv = mod.serialize_safe_csv


def test_basic_csv_with_numeric_negative_preserved():
    out = serialize_safe_csv(["Item", "Amount"], [["Coffee", -450], ["Salary", 50000]])
    assert out == "Item,Amount\r\nCoffee,-450\r\nSalary,50000\r\n"


def test_direct_formula_prefixes_neutralized():
    out = serialize_safe_csv(["Note"], [["=SUM(A1:A2)"], ["+cmd"], ["-1+1"], ["@SUM(1,2)"]])
    assert out == "Note\r\n'=SUM(A1:A2)\r\n'+cmd\r\n'-1+1\r\n\"'@SUM(1,2)\"\r\n"


def test_leading_whitespace_formula_bypass_neutralized():
    out = serialize_safe_csv(["Note"], [['   =HYPERLINK("http://evil")'], ["\t=1+1"], ["\r+2"]])
    lines = out.split("\r\n")
    assert lines[1].startswith("\"'   =HYPERLINK")
    assert lines[2].startswith("'\t=1+1")
    assert lines[3].startswith("\"'\r")


def test_rfc4180_quote_escaping():
    out = serialize_safe_csv(["Desc"], [['Say "hello", world']])
    assert out == 'Desc\r\n"Say ""hello"", world"\r\n'


def test_none_and_empty_headers():
    assert serialize_safe_csv([], []) == ""
    out = serialize_safe_csv(["A", "B"], [[None, "ok"]])
    assert out == "A,B\r\n,ok\r\n"


def test_header_formula_injection_also_neutralized():
    out = serialize_safe_csv(["=1+1"], [["safe"]])
    assert out == "'=1+1\r\nsafe\r\n"


def test_multiline_cell_quoted_and_sanitized():
    out = serialize_safe_csv(["Bio"], [["\n=1+1"]])
    assert out == "Bio\r\n\"'\n=1+1\"\r\n"


def test_row_length_mismatch_raises():
    with pytest.raises(ValueError):
        serialize_safe_csv(["A", "B"], [["only_one"]])

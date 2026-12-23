from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
safe_filename = _mod.safe_filename
def test_ok(): assert safe_filename('report.pdf') == 'report.pdf'
def test_space(): assert safe_filename('my doc.txt') == 'my_doc.txt'
def test_ext(): assert safe_filename('a_b-1.csv') == 'a_b-1.csv'
def test_case(): assert safe_filename('Notes.MD') == 'Notes.MD'
def test_traversal(): assert '/' not in safe_filename('../../etc/passwd')
def test_empty_rejected():
    with pytest.raises(ValueError): safe_filename('..')

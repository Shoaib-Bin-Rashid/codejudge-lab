from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
chunk_list = _mod.chunk_list
def test_even(): assert chunk_list([1,2,3,4], 2) == [[1,2],[3,4]]
def test_empty(): assert chunk_list([], 3) == []
def test_one(): assert chunk_list([1,2], 1) == [[1],[2]]
def test_exact(): assert chunk_list([9], 1) == [[9]]
def test_trailing(): assert chunk_list([1,2,3,4,5], 2) == [[1,2],[3,4],[5]]
def test_bad_size():
    with pytest.raises(ValueError): chunk_list([1], 0)

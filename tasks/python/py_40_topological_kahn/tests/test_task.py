from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import pytest
topo_sort = _mod.topo_sort
def test_empty(): assert topo_sort([], []) == []
def test_chain(): assert topo_sort(['a','b','c'], [('a','b'),('b','c')]) == ['a','b','c']
def test_single(): assert topo_sort(['x'], []) == ['x']
def test_dag(): assert topo_sort(['a','b','c'], [('a','c'),('b','c')]) == ['a','b','c']
def test_cycle_raises():
    with pytest.raises(ValueError): topo_sort(['a','b'], [('a','b'),('b','a')])
def test_lex_order(): assert topo_sort(['z','a'], []) == ['a','z']

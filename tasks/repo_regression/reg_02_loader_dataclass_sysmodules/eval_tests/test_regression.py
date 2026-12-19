import sys
from pathlib import Path
import pytest
from loader.dynamic import load_module_from_path

ROOT = Path(__file__).resolve().parent.parent

def test_loads_postponed_annotation_dataclass():
    mod = load_module_from_path('cj_test_dc_mod', ROOT / 'fixtures' / 'dc_mod.py')
    r = mod.Rule(cidr='10.0.0.0/8', action='DENY')
    assert r.cidr == '10.0.0.0/8' and r.action == 'DENY'

def test_failed_import_cleans_sys_modules():
    with pytest.raises(RuntimeError):
        load_module_from_path('cj_test_broken_mod', ROOT / 'fixtures' / 'broken_mod.py')
    assert 'cj_test_broken_mod' not in sys.modules

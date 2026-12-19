from pathlib import Path
from loader.dynamic import load_module_from_path

ROOT = Path(__file__).resolve().parent.parent

def test_loads_plain_module():
    mod = load_module_from_path('cj_test_plain_mod', ROOT / 'fixtures' / 'plain_mod.py')
    assert mod.double(21) == 42

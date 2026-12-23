from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
slugify = _mod.slugify
def test_basic(): assert slugify('Hello World') == 'hello-world'
def test_lower(): assert slugify('ABC') == 'abc'
def test_empty(): assert slugify('') == ''
def test_nums(): assert slugify('v2 0') == 'v2-0'
def test_punct_collapse(): assert slugify('  Hello,   World!! ') == 'hello-world'
def test_unicode_fold(): assert slugify('Café Résumé') == 'cafe-resume'

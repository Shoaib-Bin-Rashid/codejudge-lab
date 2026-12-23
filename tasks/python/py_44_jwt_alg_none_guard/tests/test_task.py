from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import base64, json, pytest
validate_jwt_header = _mod.validate_jwt_header
def enc(d): return base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
def test_ok(): assert validate_jwt_header(enc({'alg':'RS256'}), {'RS256'})['alg'] == 'RS256'
def test_none_lower():
    with pytest.raises(ValueError): validate_jwt_header(enc({'alg':'none'}), {'RS256'})
def test_bad_b64():
    with pytest.raises(Exception): validate_jwt_header('!!!', {'RS256'})
def test_typ(): assert validate_jwt_header(enc({'alg':'ES256','typ':'JWT'}), {'ES256'})['typ'] == 'JWT'
def test_alg_None_case():
    with pytest.raises(ValueError): validate_jwt_header(enc({'alg':'None'}), {'RS256'})
def test_alg_confusion():
    with pytest.raises(ValueError): validate_jwt_header(enc({'alg':'HS256'}), {'RS256'})

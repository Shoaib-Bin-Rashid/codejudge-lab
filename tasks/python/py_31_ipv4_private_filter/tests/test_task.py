from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
is_public_ipv4 = _mod.is_public_ipv4
def test_pub(): assert is_public_ipv4('8.8.8.8') is True
def test_10(): assert is_public_ipv4('10.0.0.1') is False
def test_127(): assert is_public_ipv4('127.0.0.1') is False
def test_192(): assert is_public_ipv4('192.168.1.1') is False
def test_172_16(): assert is_public_ipv4('172.16.0.5') is False
def test_metadata_169(): assert is_public_ipv4('169.254.169.254') is False

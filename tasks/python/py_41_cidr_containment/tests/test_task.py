from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
ip_in_cidrs = _mod.ip_in_cidrs
def test_hit(): assert ip_in_cidrs('10.0.1.5', ['10.0.1.0/24']) is True
def test_miss(): assert ip_in_cidrs('192.168.1.5', ['10.0.1.0/24']) is False
def test_empty(): assert ip_in_cidrs('10.0.0.1', []) is False
def test_bad_ip(): assert ip_in_cidrs('999.0.0.1', ['0.0.0.0/0']) is False
def test_slash_25(): assert ip_in_cidrs('10.0.1.200', ['10.0.1.0/25']) is False
def test_host_32(): assert ip_in_cidrs('10.0.1.2', ['10.0.1.1/32']) is False

from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
mask_ipv4_logs = _mod.mask_ipv4_logs
def test_clean(): assert mask_ipv4_logs('ok') == 'ok'
def test_hard(): assert mask_ipv4_logs('ip=192.168.1.5') == 'ip=192.168.1.xxx'
def test_empty(): assert mask_ipv4_logs('') == ''
def test_ver(): assert mask_ipv4_logs('v1.2.3') == 'v1.2.3'
def test_any_ip(): assert mask_ipv4_logs('from 10.20.30.40') == 'from 10.20.30.xxx'
def test_multi(): assert mask_ipv4_logs('1.2.3.4 -> 5.6.7.8') == '1.2.3.xxx -> 5.6.7.xxx'

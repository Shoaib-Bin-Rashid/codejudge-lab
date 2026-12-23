from pathlib import Path
from _loader import load_implementation
_mod = load_implementation(Path(__file__).resolve().parent.parent)
import hashlib, hmac
verify_webhook_sig = _mod.verify_webhook_sig
SEC = b"topsecret"
MSG = b'{"event":"paid"}'
GOOD = hmac.new(SEC, MSG, hashlib.sha256).hexdigest()
def test_valid_plain(): assert verify_webhook_sig(SEC, MSG, GOOD) is True
def test_valid_prefixed(): assert verify_webhook_sig(SEC, MSG, "sha256=" + GOOD.upper()) is True
def test_wrong_payload(): assert verify_webhook_sig(SEC, b"other", GOOD) is False
def test_empty_sig(): assert verify_webhook_sig(SEC, MSG, "") is False
def test_prefix_truncation_rejected(): assert verify_webhook_sig(SEC, MSG, GOOD[:8]) is False
def test_non_bytes_rejected(): assert verify_webhook_sig("bad", MSG, GOOD) is False  # type: ignore[arg-type]

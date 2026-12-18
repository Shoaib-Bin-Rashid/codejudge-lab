import pytest
from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
CIDRFirewall = mod.CIDRFirewall


def test_default_deny_when_empty():
    fw = CIDRFirewall()
    assert fw.evaluate("10.0.0.1") == "DENY"
    assert fw.matched_rule_count("10.0.0.1") == 0


def test_basic_ipv4_allow_and_unmatched_deny():
    fw = CIDRFirewall()
    fw.add_rule("192.168.1.0/24", "allow")
    assert fw.evaluate("192.168.1.42") == "ALLOW"
    assert fw.evaluate("192.168.2.1") == "DENY"


def test_basic_ipv6_allow():
    fw = CIDRFirewall()
    fw.add_rule("2001:db8::/32", "ALLOW")
    assert fw.evaluate("2001:db8::1") == "ALLOW"
    assert fw.evaluate("2001:db9::1") == "DENY"


def test_rejects_host_bits_in_cidr_and_invalid_action():
    fw = CIDRFirewall()
    with pytest.raises(ValueError):
        fw.add_rule("10.0.0.1/24", "ALLOW")
    with pytest.raises(ValueError):
        fw.add_rule("10.0.0.0/24", "PERMIT")
    with pytest.raises(ValueError):
        fw.evaluate("999.0.0.1")


def test_matched_rule_count_tracks_overlaps():
    fw = CIDRFirewall()
    fw.add_rule("10.0.0.0/8", "ALLOW")
    fw.add_rule("10.1.0.0/16", "ALLOW")
    assert fw.matched_rule_count("10.1.2.3") == 2


def test_longest_prefix_match_beats_earlier_broad_allow():
    fw = CIDRFirewall()
    fw.add_rule("10.0.0.0/8", "ALLOW", priority=100)
    fw.add_rule("10.20.30.40/32", "DENY", priority=0)
    assert fw.evaluate("10.20.30.40") == "DENY"
    assert fw.evaluate("10.20.30.41") == "ALLOW"


def test_equal_prefix_and_priority_deny_dominates_allow():
    fw = CIDRFirewall()
    fw.add_rule("172.16.0.0/16", "ALLOW", priority=10)
    fw.add_rule("172.16.0.0/16", "DENY", priority=10)
    assert fw.evaluate("172.16.5.5") == "DENY"


def test_ipv4_mapped_ipv6_cannot_bypass_ipv4_rules():
    fw = CIDRFirewall()
    fw.add_rule("10.0.0.0/8", "ALLOW")
    fw.add_rule("10.0.0.99/32", "DENY")
    assert fw.evaluate("::ffff:10.0.0.5") == "ALLOW"
    assert fw.evaluate("::ffff:10.0.0.99") == "DENY"
    assert fw.matched_rule_count("::ffff:10.0.0.99") == 2

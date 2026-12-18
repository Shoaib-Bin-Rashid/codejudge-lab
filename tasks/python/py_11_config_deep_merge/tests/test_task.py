from pathlib import Path
from _loader import load_implementation

mod = load_implementation(Path(__file__).resolve().parent.parent)
deep_merge_config = mod.deep_merge_config


def test_nested_dict_merge():
    base = {"db": {"host": "localhost", "port": 5432}, "debug": False}
    ov = {"db": {"port": 6432, "ssl": True}}
    assert deep_merge_config(base, ov) == {"db": {"host": "localhost", "port": 6432, "ssl": True}, "debug": False}


def test_plain_list_replaces():
    assert deep_merge_config({"tags": ["a", "b"]}, {"tags": ["c"]}) == {"tags": ["c"]}


def test_append_directive_extends_without_mutating_base():
    base = {"plugins": ["auth"]}
    ov = {"plugins": {"__append__": ["audit", "metrics"]}}
    merged = deep_merge_config(base, ov)
    assert merged == {"plugins": ["auth", "audit", "metrics"]}
    assert base == {"plugins": ["auth"]}


def test_delete_directive_only_on_true():
    base = {"legacy": {"enabled": True}, "keep": 1}
    merged = deep_merge_config(base, {"legacy": {"__delete__": True}, "keep": {"__delete__": False}})
    assert "legacy" not in merged
    assert merged["keep"] == {"__delete__": False}


def test_deep_immutability_of_inputs():
    base = {"nested": {"items": [1, 2]}}
    ov = {"extra": {"arr": [3]}}
    merged = deep_merge_config(base, ov)
    merged["nested"]["items"].append(99)
    merged["extra"]["arr"].append(88)
    assert base["nested"]["items"] == [1, 2]
    assert ov["extra"]["arr"] == [3]


def test_append_on_missing_or_non_list_creates_list():
    assert deep_merge_config({}, {"x": {"__append__": [1, 2]}}) == {"x": [1, 2]}
    assert deep_merge_config({"x": "scalar"}, {"x": {"__append__": [1]}}) == {"x": [1]}


def test_type_override_dict_to_scalar_and_back():
    assert deep_merge_config({"a": {"x": 1}}, {"a": 42}) == {"a": 42}
    assert deep_merge_config({"a": 42}, {"a": {"x": 1}}) == {"a": {"x": 1}}


def test_delete_nonexistent_key_is_noop():
    assert deep_merge_config({"a": 1}, {"missing": {"__delete__": True}}) == {"a": 1}

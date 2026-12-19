from pathlib import Path
from cfgstore.store import save_config
from cfgstore.loader import load_config

def test_valid_config_roundtrip(tmp_path: Path):
    cfg = tmp_path / 'ok.json'
    save_config(cfg, {'env': 'prod', 'retries': 3})
    assert load_config(cfg) == {'env': 'prod', 'retries': 3}

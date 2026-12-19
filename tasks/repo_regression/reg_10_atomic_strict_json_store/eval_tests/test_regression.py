from pathlib import Path
import pytest
from cfgstore.store import save_config
from cfgstore.loader import load_config

def test_nan_and_unserializable_preserve_prior_config_atomically(tmp_path: Path):
    cfg = tmp_path / 'app.json'
    save_config(cfg, {'version': 1, 'limit': 100})
    with pytest.raises(ValueError):
        save_config(cfg, {'version': 2, 'bad': float('nan')})
    assert load_config(cfg) == {'version': 1, 'limit': 100}
    with pytest.raises(TypeError):
        save_config(cfg, {'version': 3, 'obj': object()})
    assert load_config(cfg) == {'version': 1, 'limit': 100}

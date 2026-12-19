from pathlib import Path
from skillinst.frontmatter import is_valid_skill_dir

def test_rejects_missing_frontmatter(tmp_path: Path):
    bad = tmp_path / 'bad'; bad.mkdir()
    (bad / 'SKILL.md').write_text('no headers here', encoding='utf-8')
    assert is_valid_skill_dir(bad) is False

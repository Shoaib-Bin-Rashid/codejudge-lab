from pathlib import Path
from skillinst.installer import install_skills

def test_discovers_all_skills_and_updates_idempotently(tmp_path: Path):
    src, dst = tmp_path / 'src', tmp_path / 'dst'
    for sk in ('teamform', 'hard-review', 'karpathy', 'apple-design'):
        d = src / sk; d.mkdir(parents=True)
        (d / 'SKILL.md').write_text(f'name: {sk}\ndescription: v1\n', encoding='utf-8')
    first = install_skills(src, dst)
    assert sorted(first) == ['apple-design', 'hard-review', 'karpathy', 'teamform']
    # Update v1 -> v2 and re-run idempotently
    (src / 'karpathy' / 'SKILL.md').write_text('name: karpathy\ndescription: v2\n', encoding='utf-8')
    second = install_skills(src, dst)
    assert sorted(second) == ['apple-design', 'hard-review', 'karpathy', 'teamform']
    assert 'v2' in (dst / 'karpathy' / 'SKILL.md').read_text(encoding='utf-8')

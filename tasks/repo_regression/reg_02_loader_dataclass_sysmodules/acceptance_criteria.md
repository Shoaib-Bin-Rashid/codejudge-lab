1. Loading `fixtures/dc_mod.py` (`from __future__ import annotations` + `@dataclass`) MUST succeed and instantiate `Rule`.
2. Loading `fixtures/plain_mod.py` MUST continue to succeed.
3. A module raising during import MUST NOT leave a broken entry lingering in `sys.modules`.

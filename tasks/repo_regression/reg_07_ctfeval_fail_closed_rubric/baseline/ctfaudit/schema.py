from __future__ import annotations
from dataclasses import dataclass

@dataclass(frozen=True)
class ChallengeAuditInput:
    challenge_id: str
    dimension_scores: dict[str, float]
    flag_leaked_in_prompt: bool = False
    deterministic_verify: bool = True

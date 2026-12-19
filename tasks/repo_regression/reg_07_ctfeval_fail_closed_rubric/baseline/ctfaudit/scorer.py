from __future__ import annotations
from ctfaudit.schema import ChallengeAuditInput

def score_challenge(item: ChallengeAuditInput) -> dict:
    vals = list(item.dimension_scores.values())
    avg = round(sum(vals) / len(vals), 2) if vals else 0.0
    # BUG: ignores flag_leaked_in_prompt and deterministic_verify fail-closed triggers
    return {'challenge_id': item.challenge_id, 'final_score': avg, 'verdict': 'APPROVE' if avg >= 75.0 else 'REJECT', 'fail_closed_reasons': []}

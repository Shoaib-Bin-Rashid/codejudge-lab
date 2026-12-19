from ctfaudit.schema import ChallengeAuditInput
from ctfaudit.scorer import score_challenge

def test_clean_high_and_low_scores():
    good = ChallengeAuditInput('ok', {'a': 80, 'b': 90})
    assert score_challenge(good) == {'challenge_id': 'ok', 'final_score': 85.0, 'verdict': 'APPROVE', 'fail_closed_reasons': []}
    low = ChallengeAuditInput('low', {'a': 50, 'b': 60})
    assert score_challenge(low)['verdict'] == 'REJECT'

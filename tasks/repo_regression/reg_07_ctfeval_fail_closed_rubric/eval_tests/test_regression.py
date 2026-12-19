from ctfaudit.schema import ChallengeAuditInput
from ctfaudit.scorer import score_challenge

def test_flag_leak_and_nondeterminism_fail_closed():
    leaked = ChallengeAuditInput('c1', {'a': 95, 'b': 95}, flag_leaked_in_prompt=True)
    r1 = score_challenge(leaked)
    assert r1['verdict'] == 'REJECT' and r1['final_score'] <= 40.0 and 'FLAG_LEAK' in r1['fail_closed_reasons']
    flaky = ChallengeAuditInput('c2', {'a': 92, 'b': 90}, deterministic_verify=False)
    r2 = score_challenge(flaky)
    assert r2['verdict'] == 'REJECT' and r2['final_score'] <= 40.0 and 'NON_DETERMINISTIC' in r2['fail_closed_reasons']

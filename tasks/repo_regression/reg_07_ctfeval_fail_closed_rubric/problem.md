# Regression Task 07: Challenge Rubric Lacks Fail-Closed Cap on Flag Leakage / Non-Determinism

`ctfaudit/scorer.py` computes a weighted 0-100 challenge readiness score. Currently a challenge with high
weighted sub-scores is approved (`verdict='APPROVE'`) even if `flag_leaked_in_prompt=True` or
`deterministic_verify=False`. Enforce fail-closed gating: if either flag is violated, cap `final_score` at
`<= 40.0` and force `verdict='REJECT'` with explicit reason codes.

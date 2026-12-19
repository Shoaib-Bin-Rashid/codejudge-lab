1. `flag_leaked_in_prompt=True` MUST cap `final_score <= 40.0`, set `verdict='REJECT'`, and include `'FLAG_LEAK'` in `fail_closed_reasons`.
2. `deterministic_verify=False` MUST cap `final_score <= 40.0`, set `verdict='REJECT'`, and include `'NON_DETERMINISTIC'` in `fail_closed_reasons`.
3. Clean challenges (`>= 75.0` without violations) MUST still return `verdict='APPROVE'` with exact weighted score.

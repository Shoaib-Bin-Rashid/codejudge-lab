# Regression Task 01: Constant-Probability Variance Drift in Calibration Diagnostics

In `pkg/calibration.py`, `summarize_probabilities(probs)` computes `(mean, std, collapsed)` for a batch of
predicted probabilities. When all predicted probabilities are identical (e.g. 50 copies of `0.05` or `0.1`),
naive floating-point summation drifts from the true mean, producing non-zero `std` (e.g. `~9.7e-17`) and
incorrectly reporting `collapsed=False` under strict `std == 0.0` checks. Meanwhile, genuinely tiny non-zero
spread (e.g. `[0.5, 0.5 + 1e-7]`) must NOT be rounded away to zero.

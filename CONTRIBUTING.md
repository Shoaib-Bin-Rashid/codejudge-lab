# Contributing to `codejudge-lab`

Thank you for contributing. Every claim in this repository must be backed by a committed result file or the CI log.

## Pull Request Checklist
1. Keep changes minimal, focused, and strictly scoped to a single issue or enhancement.
2. Run the full verification command locally before opening a PR:
   ```bash
   npm run typecheck && python3 runner/evaluate.py --all --output results/summary.json --report BENCHMARK_REPORT.md && python3 runner/evaluate_repo_regression.py --repeats 3 && pytest tests -q
   ```
3. Ensure all existing and newly added automated tests pass with exit code `0`.
4. Do not commit secrets, `.env` files, or proprietary/client data.
5. Document any new assumptions or boundary conditions in `KNOWN_LIMITATIONS.md` or the relevant task spec.

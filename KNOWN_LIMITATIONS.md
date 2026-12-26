# Known Limitations

1. **Author-written controls.** Every task's reference, valid alternative, flawed solution and tests are written by the same author. The control runs show that the tests separate these solutions; they do not show coverage of defects the author did not anticipate.
2. **Synthetic, small tasks.** Core tasks are single-file exercises; fixtures are packages of a few files with one or two regression tests and one unrelated test.
3. **No model solve rate.** The exploratory model runs (`docs/MODEL_EVALUATION_STATUS.md`) are not a controlled comparison and were recorded on baselines that still carried defect labels.
4. **No human review.** `docs/PEER_REVIEW_PROTOCOL.md` is an unused template. The agreement statistics in `docs/CALIBRATION_REPORT.md` are computed on synthetic ratings.
5. **No sandbox.** Runs are isolated only by temporary directories and subprocess timeouts. Do not execute untrusted code with these runners.
6. **Compiler-dependent C++ details.** Some flawed C++ solutions rely on undefined behaviour, so the exact set of checks they fail can differ between compilers; only their pass/fail outcome is compared in CI.
7. **Dockerfile untested.** The `Dockerfile` is not built or run in CI.

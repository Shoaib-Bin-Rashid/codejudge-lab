# Changelog — `codejudge-lab`

## [1.0.0] — 2026-12-18

## CodeJudge-Lab v1.0.0

Initial stable release of the multi-language AI code evaluation benchmark across **Python (20)**, **C++17 (13)**, and **TypeScript (12)**.

### Verified Highlights
- **45 original software engineering tasks** covering sync consistency, concurrency, systems boundaries, cryptography/protocols, and application security
- **368 automated tests + 6 harness integrity meta-tests**
- **90 evaluated candidate implementations** (`45 valid_alt` + `45 flawed_subtle`) — **`135/135` discriminative invariants verified**
- Full structured tabular rubrics (`rubric.md`), multi-section failure analyses (`failure_analysis.md`), `CANDIDATE_REVIEWS_INDEX.md`, interactive `docs/benchmark-matrix.html`, `Dockerfile`, and green GitHub Actions CI.

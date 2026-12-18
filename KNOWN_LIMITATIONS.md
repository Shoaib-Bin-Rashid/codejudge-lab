# Known Limitations — CodeJudge-Lab

1. **Single-Process / In-Memory Isolation:** Tasks execute inside isolated test subprocesses (or Docker container) rather than a hardened rootless microVM (`gVisor`/`Firecracker`); do not run untrusted arbitrary third-party submissions directly on a host workstation without container sandboxing.
2. **External Peer Review Open:** The peer-review calibration scorecard and inter-rater template (`docs/PEER_REVIEW_PROTOCOL.md`) are ready for independent human reviewers; external review records are intentionally left empty until outside reviewers submit PR reviews.
3. **Deterministic Unit & Contract Focus:** Benchmarks emphasize algorithmic, systems, concurrency, and security contract correctness rather than distributed multi-node network chaos testing.

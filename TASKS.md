# GSMG.IO Research — Task Queue

Last reviewed: 2026-12-24  
Repository: https://github.com/mardll/gsmg-research-hub

This is the concise task list. Read [README.md](./README.md) and [FINDINGS.md](./FINDINGS.md)
first. Detailed agent ownership and acceptance criteria are in [AGENT_TASKS.md](./AGENT_TASKS.md).

## Priority 0 — Independently reproduce PR #93

- [x] Obtain exact source files and input blobs; record immutable Git blob hashes.
- [x] Reproduce the Phase 3.2.2 checkerboard known-vector output (91 characters).
- [x] Run the original joint AES script unchanged in a clean Python 3.12 / PyCryptodome 3.23.0 GitHub Actions job.
- [x] Independently reproduce candidate enumeration and normalization counts: 1,440 decoded outputs; 4,904 unique normalized forms; zero duplicates.
- [x] Read and record the explicit AES screening-hit count: 0 screening hits across 4,904 normalized forms in run 51528701555.
- [ ] Add independent OpenSSL EVP_BytesToKey / AES-CBC known-vector tests and defensive blob-envelope validation.
- [x] Independently audit Issue #108's two-character blob claim: reproduced 79-byte raw-MD5 decrypt, enumerated 4,096 Base64 variants, verified the cited WIF address is not the prize address.
- [ ] Verify any future candidate through the complete downstream derivation and published target address.

**Status:** Partial. PR #93's bounded run is reproduced (4,904 unique forms; zero AES-screen hits). Issue #108's binary decrypt is reproducible, but its downstream chain is not prize-verified. See [ISSUE108_TWO_TYPO_AUDIT.md](./ISSUE108_TWO_TYPO_AUDIT.md). Broader endgame derivation remains open. See [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md).

## Priority 1 — Validate local oracle scripts

- [x] Run python scripts/gsmg_lock_oracle.py --selftest in CI.
- [x] Run python scripts/gsmg_third_door.py --selftest in CI.
- [x] Correct invalid secp256k1 scalar handling in draft PR #6.
- [ ] Complete broader differential tests against the upstream implementation.

**Status:** Self-tests pass in GitHub Actions; scalar-range hardening is proposed in draft PR #6.

## Priority 2 — Inspect the maintained community fork

- [x] Review README and selected Markdown evidence notes.
- [x] Run the public-source inventory/evidence scan in CI.
- [ ] Review notebook-level artifacts (phase2.ipynb, phase3.2.ipynb, salphaseion.ipynb, decentraland.ipynb) and compare their actual outputs.
- [ ] Report only new, attributable leads; avoid repeating previously tested candidates.

**Status:** Initial review completed; full notebook/artifact comparison remains open. See draft PR #7.

## Priority 3 — Develop new Third Door hypotheses

- [ ] Derive transformations from official puzzle artifacts and documented clues.
- [ ] Check every proposed candidate/construction against existing wordlists and community-tested records.
- [ ] Use the Third Door oracle only after self-tests pass.
- [ ] Preserve negative results with exact search scope and provenance.

Target address: 1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9.

## Completion and reporting rules

- Claim a task before starting by adding agent, date, and branch/commit to AGENT_TASKS.md.
- Use AGENT_REPORT_TEMPLATE.md for agent reports.
- Log every meaningful run in EXPERIMENT_LOG.md.
- Keep observed facts, inferences, hypotheses, and untested ideas separate.
- Do not describe a bounded search as exhaustive unless its complete search space has actually been covered.

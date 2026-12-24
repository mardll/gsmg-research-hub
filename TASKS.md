# GSMG.IO Research — Task Queue

Last reviewed: 2026-12-24  
Repository: https://github.com/mardll/gsmg-research-hub

This is the concise task list. Read [README.md](./README.md) and [FINDINGS.md](./FINDINGS.md)
first. Detailed agent ownership and acceptance criteria are in [AGENT_TASKS.md](./AGENT_TASKS.md).

## Priority 0 — Independently reproduce PR #93

- [x] Obtain exact source files and input blobs from [PR #93](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/pull/93); record blob hashes in [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md).
- [x] Independently reproduce the phase 3.2.2 checkerboard known-vector output (91 characters; see report).
- [x] Reproduce the reported 4,904 decode-form / zero-hit result in pinned Python 3.12 / PyCryptodome CI.
- [x] Independently audit candidate enumeration, parameter coverage, normalization uniqueness, and the bounded AES-screen result.
- [ ] Verify any candidate through the complete downstream derivation, not merely printable AES plaintext.

**Status:** Bounded reproduction complete: known vector passes; 4,904 unique forms tested with 0 screen hits. The screen is not exhaustive over untested cipher/KDF interpretations. See [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md).

## Priority 1 — Validate local oracle scripts

- [x] Run `scripts/gsmg_lock_oracle.py --selftest` in GitHub Actions.
- [x] Run `scripts/gsmg_third_door.py --selftest` in GitHub Actions.
- [ ] Compare cryptographic and address-derivation behavior against the upstream implementation.
- [x] Record runtime, pinned dependencies, commands, and outputs in [EXPERIMENT_LOG.md](./EXPERIMENT_LOG.md).

**Status:** Both oracle self-tests pass in pinned CI; broader differential tests remain open.

## Priority 2 — Inspect the maintained community fork

- [x] Review Naddiseo README, selected notebook cells, evidence notes, and immutable Blob 322 source.
- [x] Compare selected source materials and reproduce the Issue #115 FAED/BYTENPHASE claim.
- [x] Test 349,441 direct FAED outputs against final Blob 322 with a positive control: 2,096,644 AES trials, no readable plaintext hit or prize-address match.
- [x] Report only new, attributable leads; preserve the bounded negative result and avoid repeating previously tested candidates.

**Status:** Targeted notebook/source audit and final Blob 322 FAED sweep complete. No verified endgame plaintext or prize-key match. Keep P2 open pending a source-supported new transform or creator clue.

## Priority 3 — Develop new Third Door hypotheses

- [ ] Derive transformations from official puzzle artifacts and documented clues.
- [ ] Check every proposed candidate/construction against existing wordlists and community-tested records.
- [ ] Use the Third Door oracle only after self-tests pass.
- [ ] Preserve negative results with exact search scope and provenance.

Target address: `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9`.

## Completion and reporting rules

- Claim a task before starting by adding agent, date, and branch/commit to [AGENT_TASKS.md](./AGENT_TASKS.md).
- Use [AGENT_REPORT_TEMPLATE.md](./AGENT_REPORT_TEMPLATE.md) for agent reports.
- Log every meaningful run in [EXPERIMENT_LOG.md](./EXPERIMENT_LOG.md).
- Keep observed facts, inferences, hypotheses, and untested ideas separate.
- Do not describe a bounded search as exhaustive unless its complete search space has actually been covered.

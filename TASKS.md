# GSMG.IO Research — Task Queue

Last reviewed: 2026-12-24  
Repository: https://github.com/mardll/gsmg-research-hub

This is the concise task list. Read [README.md](./README.md) and [FINDINGS.md](./FINDINGS.md)
first. Detailed agent ownership and acceptance criteria are in [AGENT_TASKS.md](./AGENT_TASKS.md).

## Priority 0 — Independently reproduce PR #93

- [x] Obtain exact source files and input blobs from [PR #93](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/pull/93); record blob hashes in [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md).
- [x] Independently reproduce the phase 3.2.2 checkerboard known-vector output (91 characters; see report).
- [ ] Reproduce or correct the reported 4,904 decode-form / zero-hit result (blocked: PyCryptodome unavailable in this runtime).
- [ ] Audit candidate enumeration, parameter coverage, duplicate handling, and AES verification.
- [ ] Verify any candidate through the complete downstream derivation, not merely printable AES plaintext.

**Status:** Partial. Known-vector decoder test passes; joint AES sweep remains unverified. See [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md).

## Priority 1 — Validate local oracle scripts

- [ ] Run `python3 scripts/gsmg_lock_oracle.py --selftest`.
- [ ] Run `python3 scripts/gsmg_third_door.py --selftest`.
- [ ] Compare cryptographic and address-derivation behavior against the upstream implementation.
- [ ] Record environment, commands, outputs, and any discrepancies in [EXPERIMENT_LOG.md](./EXPERIMENT_LOG.md).

**Status:** Code inspected; self-tests not yet run in the current review.

## Priority 2 — Inspect the maintained community fork

- [ ] Review [Naddiseo/gsmgio-5btc-puzzle](https://github.com/Naddiseo/gsmgio-5btc-puzzle).
- [ ] Compare its tested-candidate records and methods against the sources already represented in this repository.
- [ ] Report only new, attributable leads; avoid repeating previously tested candidates.

**Status:** Initial README audit completed. Maintained fork explicitly warns against unverified/LLM-generated claims and says Cosmic Duality remains unsolved; full notebook/artifact comparison still pending.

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

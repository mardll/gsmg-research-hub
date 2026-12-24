# GSMG.IO Research — Task Queue

Last reviewed: 2026-12-24  
Repository: https://github.com/mardll/gsmg-research-hub

This is the concise task list. Read [README.md](./README.md) and [FINDINGS.md](./FINDINGS.md)
first. Detailed agent ownership and acceptance criteria are in [AGENT_TASKS.md](./AGENT_TASKS.md).

## Priority 0 — Independently reproduce PR #93

- [x] Obtain exact source files and input blobs from [PR #93](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/pull/93); record blob hashes in [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md).
- [x] Independently reproduce the phase 3.2.2 checkerboard known-vector output (91 characters; see report).
- [x] Execute the original joint AES sweep unchanged in GitHub Actions with pinned PyCryptodome 3.23.0; recorded 4,904 decode-forms and 0 reported solved hits (run #51568727345).
- [ ] Independently audit candidate enumeration, parameter coverage, duplicate handling, and AES verification.
- [ ] Verify any candidate through the complete downstream derivation, not merely printable AES plaintext.

**Status:** Partial. The known-vector decoder passes and the original script's 4,904-form / 0-hit run has been reproduced on pinned inputs in GitHub Actions. The search remains bounded and still needs an independent coverage audit. See [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md) and [Actions run #51568727345](https://github.com/mardll/gsmg-research-hub/actions/runs/51568727345).

## Priority 1 — Validate local oracle scripts

- [x] Run `python scripts/gsmg_lock_oracle.py --selftest` in GitHub Actions — `SELFTEST OK`.
- [x] Run `python scripts/gsmg_third_door.py --selftest` in GitHub Actions — `SELFTEST OK`.
- [ ] Compare cryptographic and address-derivation edge cases independently against the upstream implementation.
- [x] Record environment, commands, outputs, and limitations in [EXPERIMENT_LOG.md](./EXPERIMENT_LOG.md).

**Status:** Both local self-tests pass on CPython 3.12.16 / cryptography 45.0.3. Independent upstream edge-case comparison remains open. See [Actions run #51568727345](https://github.com/mardll/gsmg-research-hub/actions/runs/51568727345).

## Priority 2 — Inspect the maintained community fork

- [x] Run the automated fork inventory and evidence scan; it indexed 17 selected files with an untruncated repository tree.
- [ ] Manually synthesize the findings from the generated JSON/Markdown audit artifact and compare candidate records against existing project findings.
- [ ] Report only new, attributable leads; avoid repeating previously tested candidates.

**Status:** Automated inventory completed in Actions run #51568727345 (17 files, no truncated tree); focused manual review of the four unverified notes also completed. Yellow/Blue counts restate the URL low bits; the 1141 offset idea says “Nothing found”; EO11110 remains speculative; fefefe parity explains a solver comment but its 104 coordinate does not match. No new candidate submitted. Full notebook reproduction and wider lead synthesis remain open.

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

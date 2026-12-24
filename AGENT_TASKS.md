# GSMG Research Hub — Agent Task Board

Last updated: 2026-12-24  
Repository: https://github.com/mardll/gsmg-research-hub

## Ground rules

1. Work only on the public GSMG.IO puzzle data and published puzzle artifacts. Do not target unrelated wallets or third-party accounts.
2. Never publish or claim a private key unless the complete derivation is reproducible and the resulting public address matches the published puzzle target.
3. A negative search result applies only to the exact parameter space, inputs, and code version tested. Do not call a bounded sweep a proof that a larger search is impossible.
4. Before running a wordlist, deduplicate against `wordlists/` and cite the source/provenance of every new candidate.
5. Run the relevant self-tests before any large run. Record command, commit SHA, environment, counts, and result in `EXPERIMENT_LOG.md`.
6. Separate observed facts, hypotheses, and speculation. Preserve failed experiments; do not silently overwrite them.
7. Do not commit private exports, credentials, API tokens, or copyrighted book scans. Keep large/raw datasets out unless licensing and provenance are clear.

## Active work

### P0 — Reproduce PR #93's endgame claim independently
- **Owner:** ChatGPT / independent reviewer
- **Status:** Original bounded script executed in GitHub Actions on pinned inputs: 4,904 decode-forms, 0 reported solved hits. Coverage audit and independent validation remain open. See run #51568727345 and the latest experiment-log entry.
- **Source:** https://github.com/puzzlehunt/gsmgio-5btc-puzzle/pull/93
- **Files of interest:** `_work/joint_attack.py`, `_work/cb2.py`, `_work/salphaseion_blob.txt`, `_work/cosmic_blob.txt`.
- **Tasks:**
  - Re-run the phase 3.2.2 checkerboard validation from a clean checkout.
  - Reproduce the reported 4,904 decode-form count exactly; record the parameter combinations and duplicate handling.
  - Audit every candidate generation branch and ensure no intended mapping, escape, transposition, or normalisation is silently omitted.
  - Replace the printable-plaintext heuristic with full validation of the expected downstream artifact (including target address/public-key checks wherever applicable).
  - Report the exact scope of the search; do not describe the finite sweep as exhaustive over all alphabets.
- **Acceptance:** clean reproducible command, logs, test vectors, and independent confirmation or correction of the 0-hit claim.

### P1 — Audit the local oracle scripts
- **Owner:** Claude Code / Python implementation; ChatGPT reviews independently.
- **Status:** Both `--selftest` commands executed in GitHub Actions and returned `SELFTEST OK`. Independent comparison of edge cases against upstream remains open.
- **Files:** `scripts/gsmg_lock_oracle.py`, `scripts/gsmg_third_door.py`.
- **Tasks:** run both `--selftest`; compare outputs against upstream `floflo777/open-crypto-puzzles`; verify secp256k1, Base58Check, RIPEMD160, AES KDF/padding, compressed and uncompressed address handling; check all edge cases and document dependency versions.
- **Acceptance:** self-test output attached to the log, plus test vectors and any differences from upstream.

### P2 — Find the maintained community fork
- **Owner:** Gemini / web research agent.
- **Status:** Automated inventory (17 selected files, tree not truncated) and focused review of four unverified notes completed. Yellow/Blue count is a restatement of the URL LSB; 1141 hypothesis reports no result; EO11110 remains speculative; fefefe parity only explains a community remark. No new oracle candidate produced. Full notebook-by-notebook reproduction remains open.
- **Lead:** https://github.com/Naddiseo/gsmgio-5btc-puzzle
- **Tasks:** inspect its README, tested-candidate records, latest commits, and whether PR #93's work or conclusions are discussed. Report only original, non-duplicated leads.

### P3 — Third Door new hypotheses
- **Owner:** Gemini (independent ideas), ChatGPT (formalisation), Claude Code (tests).
- **Status:** Existing script covers documented constructions; no new verified construction.
- **Target:** `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9`.
- **Tasks:** derive hypotheses from official puzzle artifacts, not random phrase generation; specify transformation before testing; avoid repeating the >25M tested textual candidates reported upstream.

### P4 — Mine floflo777/open-crypto-puzzles' own GSMG analysis files
- **Owner:** unassigned.
- **Status:** not started; we've only read that repo's top-level summary table so far.
- **Source:** `floflo777/open-crypto-puzzles`, files `analysis/tested.md` and
  `analysis/leads.md` for the GSMG entry specifically.
- **Tasks:** read both files in full; extract (a) any candidate/lead explicitly marked
  as not yet tried, (b) the exact scope of the claimed ">11,000 passwords / 40 readings"
  and ">25M text candidates" so P0/P3 stop guessing at what's already ruled out.
- **Acceptance:** direct quotes (not paraphrased numbers) added to `EXPERIMENT_LOG.md`.

### P5 — Candidate-dedup tooling
- **Owner:** unassigned.
- **Status:** not started. Rule 4 above currently depends on someone remembering to
  manually `grep -i` before adding candidates.
- **Tasks:** write `scripts/check_new_candidates.py` — takes a new candidate file,
  diffs it against everything already in `wordlists/`, prints only genuinely new lines.
- **Acceptance:** script committed and used at least once on a real candidate batch
  (logged in `EXPERIMENT_LOG.md`).

### P6 — Chain3/Chain4 pipeline (PR #68) — re-derive or retire
- **Owner:** unassigned.
- **Status:** not started. PR #68's chain4.bin pipeline is unverified and internally
  disputed — two reported reproductions give different hashes/sizes, and the PR itself
  says the final key was not found.
- **Tasks:** either independently re-derive it from Chain 1–3 outputs (the XOR mask,
  the AES key construction) and settle which reproduction is right, or determine it's
  not reconstructable from public information and say so plainly.
- **Acceptance:** `EXPERIMENT_LOG.md` verdict: "re-derived, matches reproduction X" /
  "re-derived, matches neither, here are our numbers" / "not reconstructable, here's why."

## Suggested division of labour

- **ChatGPT:** cryptanalytic reasoning, independent validation, experiment design, and review of claims.
- **Claude Code:** reproducible Python implementation, test harnesses, performance profiling, and commits.
- **Gemini:** independent literature/community research and alternative hypotheses.
- **GitHub Copilot:** local code review, tests, and refactoring suggestions.
- **Human maintainer:** approve merges, confirm provenance, and control repository access.

Agents should claim a task by adding their handle, date, and branch/commit to the relevant section. Do not assume another AI can see this repository unless it has been explicitly connected or given the repository URL and access.

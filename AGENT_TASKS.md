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
- **Owner:** GPT Cryptography Researcher; GPT Code Engineer prepares reproducible tooling; GPT Independent Reviewer validates claims.
- **Status:** P0 baseline run logged in GitHub Actions: 4,904 decode-forms, zero reported solved hits; audit of parameter coverage and duplicates remains open.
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
- **Owner:** GPT Cryptography Researcher validates cryptographic behavior; GPT Code Engineer designs tests; GPT Independent Reviewer checks results.
- **Status:** Both local oracle self-tests passed in the recorded parallel Actions run; independent upstream edge-case comparison remains open.
- **Files:** `scripts/gsmg_lock_oracle.py`, `scripts/gsmg_third_door.py`.
- **Tasks:** run both `--selftest`; compare outputs against upstream `floflo777/open-crypto-puzzles`; verify secp256k1, Base58Check, RIPEMD160, AES KDF/padding, compressed and uncompressed address handling; check all edge cases and document dependency versions.
- **Acceptance:** self-test output attached to the log, plus test vectors and any differences from upstream.

### P2 — Find the maintained community fork
- **Owner:** GPT OSINT Researcher; GPT Puzzle Investigator checks artifact relevance.
- **Status:** 17-file inventory completed and four unverified notes inspected; remaining notebook/source synthesis is open.
- **Lead:** https://github.com/Naddiseo/gsmgio-5btc-puzzle
- **Tasks:** inspect its README, tested-candidate records, latest commits, and whether PR #93's work or conclusions are discussed. Report only original, non-duplicated leads.

### P3 — Third Door new hypotheses
- **Owner:** GPT Puzzle Investigator (hypotheses), GPT Mathematical Analyst (formalisation), GPT Independent Reviewer (review).
- **Status:** Draft report in PR #17 records that public primary evidence has not yet supported a new non-duplicated construction; authenticated provenance for the colour/prime/zeroing clue remains the key gap.
- **Target:** `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9`.
- **Tasks:** derive hypotheses from official puzzle artifacts, not random phrase generation; specify transformation before testing; avoid repeating the >25M tested textual candidates reported upstream.

### P4 — Mine floflo777/open-crypto-puzzles' own GSMG analysis files
- **Owner:** GPT OSINT Researcher; GPT Independent Reviewer checks provenance.
- **Status:** Draft audit report in PR #15 pins floflo sources and records the 11,473 valid-padding plaintext / 40-reading documentation discrepancy. Independent validation of any new lead remains open.
- **Source:** `floflo777/open-crypto-puzzles`, files `analysis/tested.md` and
  `analysis/leads.md` for the GSMG entry specifically.
- **Tasks:** read both files in full; extract (a) any candidate/lead explicitly marked
  as not yet tried, (b) the exact scope of the claimed ">11,000 passwords / 40 readings"
  and ">25M text candidates" so P0/P3 stop guessing at what's already ruled out.
- **Acceptance:** direct quotes (not paraphrased numbers) added to `EXPERIMENT_LOG.md`.

### P5 — Candidate-dedup tooling
- **Owner:** GPT Code Engineer drafts scripts/tests; GPT Independent Reviewer audits the draft; Python Data Steward maintains indexes; maintainer or authorized coding session applies approved patches.
- **Status:** Draft implementation and tests are in PR #13. Focused in-session checks passed, but full CI and demonstration on a real candidate batch remain pending.
- **Tasks:** write `scripts/check_new_candidates.py` — takes a new candidate file,
  diffs it against everything already in `wordlists/`, prints only genuinely new lines.
- **Acceptance:** script committed and used at least once on a real candidate batch
  (logged in `EXPERIMENT_LOG.md`).

### P6 — Chain3/Chain4 pipeline (PR #68) — re-derive or retire
- **Owner:** GPT Cryptography Researcher and GPT Mathematical Analyst; GPT Independent Reviewer audits.
- **Status:** Audit report in PR #16 concludes the disputed pipeline is not reconstructable from the currently available public artifacts; re-open only if the missing byte-level inputs become available.
- **Tasks:** either independently re-derive it from Chain 1–3 outputs (the XOR mask,
  the AES key construction) and settle which reproduction is right, or determine it's
  not reconstructable from public information and say so plainly.
- **Acceptance:** `EXPERIMENT_LOG.md` verdict: "re-derived, matches reproduction X" /
  "re-derived, matches neither, here are our numbers" / "not reconstructable, here's why."

## Suggested division of labour

- **ChatGPT coordinator:** cryptanalytic reasoning, experiment design, synthesis, and review of claims.
- **GPT Code Engineer:** draft reproducible Python scripts, tests, patches, and measured optimizations; changes remain subject to maintainer review.
- **GPT Independent Reviewer:** independently audit code and research claims, and challenge false positives/coverage.
- **GPT OSINT Researcher:** primary-source research, provenance, and archive/fork analysis.
- **GPT Puzzle Investigator:** official clue/artifact analysis and falsifiable hypotheses.
- **GPT Mathematical Analyst:** formal derivations, invariants, and search-space estimates.
- **Human maintainer:** configure OPENAI_API_KEY, approve merges, confirm provenance, and control repository access.

Agents should claim a task by adding their handle, date, and branch/commit to the relevant section. Do not assume another AI can see this repository unless it has been explicitly connected or given the repository URL and access.

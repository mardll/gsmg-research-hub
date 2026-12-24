# GSMG Research Hub — Agent Task Board

Last updated: 2026-12-24  
Repository: https://github.com/mardll/gsmg-research-hub

## Ground rules

1. Work only on the public GSMG.IO puzzle data and published puzzle artifacts. Do not target unrelated wallets or third-party accounts.
2. Never publish or claim a private key unless the complete derivation is reproducible and the resulting public address matches the published puzzle target.
3. A negative search result applies only to the exact parameter space, inputs, and code version tested. Do not call a bounded sweep a proof that a larger search is impossible.
4. Before running a wordlist, deduplicate against wordlists/ and cite the source/provenance of every new candidate.
5. Run the relevant self-tests before any large run. Record command, commit SHA, environment, counts, and result in EXPERIMENT_LOG.md.
6. Separate observed facts, hypotheses, and speculation. Preserve failed experiments; do not silently overwrite them.
7. Do not commit private exports, credentials, API tokens, or copyrighted book scans. Keep large/raw datasets out unless licensing and provenance are clear.

## Active work

### P0 — Reproduce PR #93's endgame claim independently
- **Owner:** ChatGPT / independent reviewer
- **Status:** Known-vector test and original CI execution pass; independent 1,440-output / 4,904-unique-form count audit added. The pinned bounded sweep has completed: 4,904 unique normalized forms; the original AES screen reported 0 hits in CI run 51528701555. Further KDF/transform coverage and full downstream verification remain open.
- **Source:** https://github.com/puzzlehunt/gsmgio-5btc-puzzle/pull/93
- **Pinned source commit:** 2c97f4472bda49f983f3b2fb3da454e665d57e6e
- **Files of interest:** _work/joint_attack.py, _work/cb2.py, _work/salphaseion_blob.txt, _work/cosmic_blob.txt.
- **Tasks:**
  - Re-run the Phase 3.2.2 checkerboard validation from an immutable source checkout.
  - Keep an independently reproducible candidate/normalization count; do not conflate candidate outputs with normalized text forms.
  - Preserve the exact run result: 4,904 unique forms; 0 AES-screen hits in run 51528701555. Do not generalize this to untested interpretations.
  - Add OpenSSL EVP_BytesToKey / AES-CBC known-positive and negative vectors, plus blob-envelope and ciphertext-length checks.
  - Require full downstream structure and target-address verification for any future candidate.
  - Report exact search scope; do not describe the finite sweep as exhaustive over all alphabets.
- **Additional audit:** Issue #108 raw-MD5 decrypt reproduced; 4,096 two-position Base64 variants yielded 64 padding-valid outputs, and its selected WIF derives a non-prize P2PKH address. See `ISSUE108_TWO_TYPO_AUDIT.md`.
- **Acceptance:** clean reproducible command, immutable inputs, exact counts, test vectors, and independent confirmation or correction of the AES-screen result.

### P1 — Audit the local oracle scripts
- **Owner:** ChatGPT reviewer; independent implementation review still needed
- **Status:** Both local oracle self-tests pass in GitHub Actions. Draft PR #6 proposes scalar-range hardening; broader differential testing remains open.
- **Files:** scripts/gsmg_lock_oracle.py, scripts/gsmg_third_door.py.
- **Tasks:** compare outputs against upstream floflo777/open-crypto-puzzles; verify secp256k1, Base58Check, RIPEMD160, AES KDF/padding, compressed and uncompressed address handling; test edge cases and record dependency versions.
- **Acceptance:** self-test output attached to the log, plus differential vectors and any discrepancies.

### P2 — Inspect the maintained community fork
- **Owner:** ChatGPT / independent reviewer
- **Status:** README and selected Markdown evidence notes reviewed; source inventory ran in CI. Notebook-level inspection remains open.
- **Lead:** https://github.com/Naddiseo/gsmgio-5btc-puzzle
- **Tasks:** inspect phase2.ipynb, phase3.2.ipynb, salphaseion.ipynb, and decentraland.ipynb; compare actual code/results with the findings already recorded. Report only original, non-duplicated leads.

### P3 — Third Door new hypotheses
- **Owner:** ChatGPT (formalisation) / independent agent (alternative hypotheses)
- **Status:** Existing documented candidate checks exist; no new verified construction.
- **Target:** 1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9.
- **Tasks:** derive transformations from official puzzle artifacts; specify the transformation before testing; deduplicate against documented community tests.

## Suggested division of labour

- **ChatGPT:** cryptanalytic reasoning, independent validation, experiment design, and review of claims.
- **Claude Code:** reproducible Python implementation, test harnesses, performance profiling, and commits.
- **Gemini:** independent literature/community research and alternative hypotheses.
- **GitHub Copilot:** local code review, tests, and refactoring suggestions.
- **Human maintainer:** approve merges, confirm provenance, and control repository access.

Agents should claim a task by adding their handle, date, and branch/commit to the relevant section. Do not assume another AI can see this repository unless it has been explicitly connected or given the repository URL and access.

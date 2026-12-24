# GSMG Research Hub — Experiment Log

Use one entry per distinct run. Do not replace old results.

## 2026-12-24 — Repository and PR #93 review

- **Reviewer:** ChatGPT (GitHub connector; static source inspection).
- **Repository:** `mardll/gsmg-research-hub`, branch `main`.
- **Local files inspected:** `FINDINGS.md`, `scripts/gsmg_lock_oracle.py`, `scripts/gsmg_third_door.py`.
- **External source:** [PR #93](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/pull/93), title: “Add cryptanalysis of the unsolved SalPhaseIon/Cosmic Duality endgame”.
- **PR state observed:** open; no merge timestamp in fetched metadata. One commenter (Naddiseo, 2026-08-20) says the upstream repository is abandoned/noisy and points to a maintained fork: https://github.com/Naddiseo/gsmgio-5btc-puzzle.
- **PR files confirmed:** `_work/joint_attack.py`, `_work/cb2.py`, `_work/salphaseion_blob.txt`, `_work/cosmic_blob.txt`, and supporting analysis/data.
- **Static review observations:**
  1. `joint_attack.py` searches a bounded set of keyword-derived checkerboard alphabets, two a–i digit mappings, three transposition modes, three over-encryption choices, and three escape pairs.
  2. It tries SHA-256(answer)-hex and raw answer as AES passphrases, and accepts a plaintext candidate using PKCS#7 plus a printable-character threshold.
  3. The script uses PyCryptodome (`Crypto.Cipher.AES`) and expects local blob files; a clean environment setup and exact invocation are not documented in the file itself.
  4. The bounded 0-hit result does **not** prove all possible checkerboard alphabets or all interpretations are impossible. The “26!” statement in the PR FINDINGS is a broad theoretical observation, not a demonstrated lower bound for every structurally constrained search.
  5. The printable-plaintext heuristic is useful as a screening test but should not be the final verifier. A candidate should be carried through the full expected derivation and checked against the published puzzle target.
  6. The local oracle scripts were inspected statically only. No self-test or wordlist run was performed during this review.
- **Outcome:** no puzzle solution; PR #93's 0-hit result remains **unreproduced** by this repository.
- **Next:** P0 in `AGENT_TASKS.md`.

## Template

### YYYY-MM-DD — Short experiment name
- **Agent / reviewer:**
- **Commit SHA:**
- **Question / hypothesis:**
- **Inputs and provenance:**
- **Exact command:**
- **Environment / dependencies:**
- **Self-tests:**
- **Search space / parameter values:**
- **Candidates or cases tested:**
- **Result:**
- **Independent verification:**
- **Limitations / what this does not prove:**
- **Artifacts / output paths:**
- **Next action:**

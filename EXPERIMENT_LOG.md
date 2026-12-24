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

## 2026-12-23 — New candidate batch from puzzlehunt/gsmgio-5btc-puzzle (0 hits)

- **Agent / reviewer:** Claude (Sonnet 5, Claude.ai session).
- **Commit SHA:** f870728 (scripts/wordlists as of initial commit).
- **Question / hypothesis:** Do seven candidate passphrases surfaced from a web search
  of `puzzlehunt/gsmgio-5btc-puzzle` issue #78 ("complete cryptographic data archive")
  open the SalPhaseIon lock or the third door? Candidates: `jacquefresco`,
  `giveitjustonesecond`, `heisenbergsuncertaintyprinciple`, `matrixsumlist`,
  `thispassword`, `yourlastcommand`, `secondanswer`.
- **Inputs and provenance:** web search result, NOT `floflo777/open-crypto-puzzles`.
  Checked first against existing `wordlists/` content: `heisenbergsuncertaintyprinciple`,
  `matrixsumlist`, `thispassword`, `yourlastcommand` were already present from a prior
  session; `jacquefresco`, `giveitjustonesecond`, `secondanswer` were genuinely new.
- **Exact command:**
  `python3 scripts/gsmg_lock_oracle.py --stdin < wordlists/gsmg_new_candidates_2026-12-23.txt`
  and the same with `scripts/gsmg_third_door.py --stdin`.
- **Environment / dependencies:** Python 3.13, stdlib `cryptography` package (lock
  oracle), no external deps for third_door.
- **Self-tests:** both scripts' `--selftest` passed before the run.
- **Search space / parameter values:** 25 lines in
  `wordlists/gsmg_new_candidates_2026-12-23.txt` — the 7 base candidates plus case
  variants (lower/Title/UPPER), space/underscore separators, and a few concatenations.
- **Candidates or cases tested:** 25 against each of the two oracles (50 total attempts).
- **Result:** 0 match on both the SalPhaseIon lock and the third door.
- **Independent verification:** not yet done by a second agent.
- **Limitations / what this does not prove:** only these 25 exact strings/separators
  were tried; no stemming, translation, or transformation beyond case/separator
  variants. Source credibility is low (see FINDINGS.md) — do not treat this as closing
  off the underlying clue words, only these literal renderings of them.
- **Artifacts / output paths:** `wordlists/gsmg_new_candidates_2026-12-23.txt`.
- **Next action:** none pursued from this specific batch; superseded by P0–P6 above.

## 2026-12-24 — PR #93 independent reproduction (partial)

- **Reviewer:** ChatGPT.
- **Exact PR head:** `2c97f4472bda49f983f3b2fb3da454e665d57e6e`.
- **Fetched source hashes:** `cb2.py` = `cbf24a9b5e14e59a28621576e00cbaa17edbe2a4`; `joint_attack.py` = `615bb7ef0dd0e6a922ffdb990bfa8fac53b36802`; SalPhaseIon blob = `67163fb3c398f3b854a06c2dc656bdeb09054561`; Cosmic blob = `88296e78fdb03da5e55a97690bd4ac0fe756a396`.
- **Reproduction A:** Independently executed the same decoder construction and parsing logic from `cb2.py` on its exact 149-digit known Phase 3.2.2 sample, alphabet `FUBCDORA.LETHINGKYMVPS.JQZXW`, escapes 1/4. Output exactly: `INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE` (91 chars). PASS.
- **Reproduction B:** Joint AES sweep not run. Python environment lacks `Crypto.Cipher.AES` / PyCryptodome. Do not claim the reported 4,904 decode-forms / 0-hit result is reproduced.
- **Audit:** `joint_attack.py` is a bounded enumeration (16 keyword/seed alphabets, two a–i mappings, three fixed escape pairs, three transposition variants, three over-encryption choices, six normalizations, and two AES passphrase forms). This cannot establish impossibility outside that search space. PKCS#7 + printable-byte threshold is a screening filter, not final puzzle verification.
- **Portability note:** `blueyellow_attack.py` includes a hard-coded Windows path; not portable without editing.
- **Environment:** no PyCryptodome; no AES runtime test. No private key found.
- **Full report:** [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md).
- **Next:** install/declare PyCryptodome in a clean environment, run the joint script with exact blob hashes, verify unique-form counts, and then run the two local oracle self-tests.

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

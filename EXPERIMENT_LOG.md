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


## 2026-12-24 — Direct FAED intermediates tested against final Blob 322

- **Reviewer:** ChatGPT.
- **CI:** [run 51535707779](https://github.com/mardll/gsmg-research-hub/actions/runs/51535707779), all four jobs passed.
- **Immutable terminal source:** Naddiseo repository commit `9e61693404ef74e8e681598116d371924f399ffa`; notebook `phase3.2.ipynb` Git blob `b17a0c00a7d3fbfa5e01d3745f765cddec8b3953`.
- **Blob 322 validation:** `Salted__`; salt `b45a5e3d827593ca`; decoded length 96 B; ciphertext 80 B; decoded SHA256 `291dfd6f3e759ec2e272b35a00c24907da70c3e7a9291b4c13605c7b0b4f3de9`.
- **Positive control:** raw five-token concatenation + EVP-MD5 + AES-256-CBC against the opened SalPhaseIon side blob reproduced the 79-byte control plaintext, SHA256 `1449a2178eea7c0e3fabac8c1ad2afa294be4fc1800c594a025a056e88c626bf`.
- **Candidate representations (unique objects):** one fixed grouped-sums string; 43,680 each of Vigenère plaintext (63 chars), post-`YIN` text (60), alternating stream A (30), stream B (30), raw XOR values (30 bytes), packed 5-bit XOR values (19 bytes), full spiral (30 symbols), and spiral tail (20 symbols). Total **349,441** candidate objects.
- **Passwords/KDF:** raw candidate bytes and SHA256(candidate).hexdigest() ASCII; EVP_BytesToKey MD5 and SHA-256; AES-256-CBC / PKCS#7. Every object was tested against Blob 322; tails and full spirals were also tested against SalPhaseIon and Cosmic side blobs.
- **Total trials:** **2,096,644**.
- **PKCS#7-valid:** **8,326** total: Cosmic 1,414; SalPhaseIon 1,444; Blob 322 5,468. By Blob 322 candidate type: tail20 645; full spiral30 682; Vigenère plaintext63 667; post-YIN60 724; stream A 661; stream B 687; raw XOR bytes 685; packed 5-bit XOR bytes 717; fixed grouped-sums63 0.
- **Plaintext screening:** max printable fraction 58.23% overall (Blob 322 58.23%; SalPhaseIon 55.70%; Cosmic 42.65%); 0 outputs at or above 60%; 0 at the >85% threshold.
- **Address validation:** WIF/hex encodings and sliding 32-byte windows in short SalPhaseIon/Blob 322 plaintexts checked against compressed and uncompressed P2PKH derivation; **0 prize-address matches**.
- **Artifact:** [naddiseo-fork-audit.zip](https://github.com/mardll/gsmg-research-hub/actions/runs/51535707779/artifacts/17747872301), containing the full JSON report and padding-valid records.
- **Disposition:** the direct FAED/BYTENPHASE candidate family does not open final Blob 322 under the tested password forms/KDFs. The known-positive control and pinned blob hashes passed. This is a bounded negative result; another cipher/encryption/intertwined-password construction may still exist.

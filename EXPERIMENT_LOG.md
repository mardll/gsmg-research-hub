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


## 2026-12-24 — GitHub Actions parallel run #51568727345 (P0/P1/P2)

- **Execution type:** deterministic GitHub Actions jobs, not independent LLM agents.
- **Trigger:** `pull_request` validation for PR #14, “Add parallel DeepSeek, Gemini, and Claude API research agents”.
- **Run URL:** https://github.com/mardll/gsmg-research-hub/actions/runs/51568727345
- **PR merge-context SHA tested:** `af00163003d8ccd2588d084be23af233dcba01c5`.
- **PR #14 head SHA:** `dbccdf75f075c3ae8a3dc6c1313e0b122aa64f34`.
- **Environment:** Ubuntu 26.04 GitHub-hosted runner; CPython 3.12.16.
- **Overall workflow result:** success. Each of the three research jobs completed successfully.

### P0 — PR #93 VIC / joint AES reproduction

- **Immutable upstream source commit:** `2c97f4472bda49f983f3b2fb3da454e665d57e6e`.
- **Fetched blob IDs (verified by `git hash-object` in the workflow):**
  - `cb2.py`: `cbf24a9b5e14e59a28621576e00cbaa17edbe2a4`
  - `joint_attack.py`: `615bb7ef0dd0e6a922ffdb990bfa8fac53b36802`
  - `salphaseion_blob.txt`: `67163fb3c398f3b854a06c2dc656bdeb09054561`
  - `cosmic_blob.txt`: `88296e78fdb03da5e55a97690bd4ac0fe756a396`
- **Dependencies:** PyCryptodome 3.23.0.
- **Commands executed:** `python cb2.py` and `python joint_attack.py` (the latter unmodified).
- **Known-vector result:** phase 3.2.2 checkerboard output matched the expected 91-character string; the log printed `decoder OK`.
- **Joint AES run result:** `decode_forms_tested=4904`; `reported_solved_hits=0`. The program log ended with: `done. tested 4904 decode-forms against AES. (no SOLVED line above = no hit)`.
- **Artifacts:** `pr93-reproduction`, Actions artifact ID `17760766492`, SHA-256 `bff72d3fb951466464be60980779d22e21cd0ad45892fe20ea01845ed3684837`. The ZIP includes source inputs, `cb2-validation.log`, `joint_attack.log`, and `run-counts.txt`.
- **Interpretation:** the repository has now reproduced the original script's reported 4,904-form / zero-solved-hit run on its pinned input files. This confirms that bounded run's own result; it does not prove the full puzzle keyspace is exhausted or that the checkerboard hypothesis is the intended final mechanism. The printable/padding filter remains a screening test, not a puzzle-specific final verifier.
- **Still open:** independently audit every generation dimension, duplicate/normalization handling, and whether the bounded parameter grid omits plausible clue-grounded forms. No key or puzzle solution was found.

### P1 — Local oracle self-tests

- **Dependencies:** `cryptography==45.0.3`; CPython 3.12.16; RIPEMD160 was available via `hashlib`.
- **Commands:** `python scripts/gsmg_lock_oracle.py --selftest` and `python scripts/gsmg_third_door.py --selftest`.
- **Results:** both returned `SELFTEST OK`.
- **Lock-oracle checks in the log:** on-chain escrow public-key HASH160 maps to the expected address; SHA-256("causality") decrypts the phase-2 blob; a wrong password gives invalid padding; MD5 fails for that phase-2 blob; the published 96-byte SalPhaseIon blob structure is recognized.
- **Third-Door oracle checks in the log:** the known raw-padded and bit-reversed-padded image URL preimages map to their two known planted addresses; scalar 1 maps to known compressed and uncompressed Bitcoin test addresses.
- **Interpretation:** these are self-tests and positive controls, not evidence that any candidate opens the final puzzle lock or Third Door.
- **Still open:** compare implementation edge cases against the upstream oracle independently and record any discrepancies.

### P2 — Maintained Naddiseo fork inventory

- **Command:** `python tools/audit_naddiseo_fork.py --repo Naddiseo/gsmgio-5btc-puzzle --output-dir fork-audit`.
- **Result:** indexed 17 selected files from the fork's `master` branch; `tree_truncated=False`.
- **Pinned recent commit at run time:** `9e61693404ef74e8e681598116d371924f399ffa` (2026-09-29T18:26:50Z). Repository metadata last updated 2026-11-15T13:04:01Z.
- **Artifact:** `naddiseo-fork-audit`, artifact ID `17759844475`, SHA-256 `b39133f49e8712c253f8b66aa340af64de7fdab9ac2ba48ee3b09b75925c6496`. It contains `naddiseo_fork_audit.json` and `naddiseo_fork_audit.md`.
- **Notable navigation hits:** the fork README explicitly labels some attempted solutions as unverified; `unverified/phase0_yellow_blue_counts.md` says the 9/15 colour counts restate the URL's low-bit pattern and should not be repeated as a new input; `unverified/phase3.2_1141.md` contains an unverified 1141-offset AES idea. These are not validated solutions and require source-grounded review before any experiment.
- **Interpretation:** the automated inventory completed and produced an artifact, but the scan is a navigation aid, not a full independent validation of all 17 files or all community claims. P2 remains open for manual synthesis and deduplication.

### Workflow distinction

The separate workflow “GSMG multi-agent worker” had recent `issue_comment` runs with conclusion `skipped`. Its `gsmg-multi-agent.yml` condition requires a trusted repository collaborator to include `@claude` in the comment, or the owner to apply the `ai-agent` label. These skipped runs did **not** start Claude. The other PR #14 workflow did run deterministic code/scan jobs; it did **not** call DeepSeek, Gemini, or Claude APIs.

- **Independent verification:** not yet done by a second model/process.
- **Next action:** update P0/P1/P2 task statuses; separately audit the PR #93 enumeration and the unverified Naddiseo leads before designing any new search.

### P2 manual synthesis of selected unverified-fork notes (2026-12-24)

The Actions inventory artifact was unpacked and the following pinned files were opened individually at Naddiseo fork commit `9e61693404ef74e8e681598116d371924f399ffa`:

| Path | Blob SHA | Review result |
|---|---|---|
| `unverified/phase0_yellow_blue_counts.md` | `ad1b59aa3c70dc545be2cb789572a404e132d88b` | The 24-cell Blue/Yellow bit string exactly equals the least-significant bits of `gsmg.io/theseedisplanted`; it is not an independent input. Mark as a negative/deduplicated lead, not a new Third Door candidate. |
| `unverified/phase3.2_1141.md` | `825c5abb51a454767aaa396d4c32ef3aebe42e83` | Proposes `sha256(s[1141:x])` as an AES key, but the file itself ends with “Nothing found”. No supporting decrypt/vector is supplied. Keep explicitly unverified; do not sweep arbitrary x ranges without an author-grounded reason. |
| `unverified/11110.md` | `e6ee149611b63ab4d97da19a38a82e0925659568` | Presents an EO 11110 interpretation derived from the LSB bit string and historical context. This is a speculative clue chain, not a reproducible password/decryption or oracle hit. Preserve as a candidate interpretation only. |
| `unverified/phase0_fefefe_parity.md` | `7353691c49f9e6727d631f77793876b508ce9d7f` | Explains a community remark via hex-digit parity (`FEFEFE -> 101010 -> 42`), but says the “104” coordinate does not match the measured spiral index (163). Not a verified puzzle step. |

The fork README's own unverified-solutions note (blob `18b0bbd9c79de17bade813c62ee33f0ee5025281`) describes this directory as unverified/unverifiable material and requests that such claims remain clearly labelled. The top-level README also explicitly warns against submitting LLM-generated solutions. These statements reinforce our source-quality rule: treat the fork as an evidence/navigation index, not as a validated solution source.

**P2 status after this review:** the automated inventory and a focused manual review of its highest-signal unverified notes are complete. A complete notebook-by-notebook independent reproduction is not complete. No new candidate was sent to either oracle.

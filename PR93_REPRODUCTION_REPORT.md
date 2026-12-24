# PR #93 — Independent Reproduction Report

Date: 2026-12-24  
Reviewer: ChatGPT  
Source PR: https://github.com/puzzlehunt/gsmgio-5btc-puzzle/pull/93  
PR head: `2c97f4472bda49f983f3b2fb3da454e665d57e6e`  
Scope: phase 3.2.2 decoder validation, source audit, and feasibility of reproducing the reported joint AES sweep.

## Executive result

- **Phase 3.2.2 VIC/straddling-checkerboard validation: reproduced.** The exact 149-digit sample, alphabet `FUBCDORA.LETHINGKYMVPS.JQZXW`, and escape digits 1/4 decode to the expected 91-character message beginning `INCASEYOUMANAGETOCRACK` and ending `NEEDFUNDSTOLIVE`.
- **PR #93 joint attack: executed in GitHub Actions on 2026-12-24.** The original `joint_attack.py` was run unchanged with PyCryptodome 3.23.0 against the exact pinned blob inputs. Its log reports `done. tested 4904 decode-forms against AES`; parsing the log yields 4,904 forms and 0 `[+++ SOLVED` hits. This reproduces the script's bounded run, not the entire possible puzzle search space.
- **No private key or puzzle solution found.**

## Exact source artifacts inspected

Fetched from PR head `2c97f4472bda49f983f3b2fb3da454e665d57e6e`:

| File | Blob SHA |
|---|---|
| `_work/cb2.py` | `cbf24a9b5e14e59a28621576e00cbaa17edbe2a4` |
| `_work/joint_attack.py` | `615bb7ef0dd0e6a922ffdb990bfa8fac53b36802` |
| `_work/salphaseion_blob.txt` | `67163fb3c398f3b854a06c2dc656bdeb09054561` |
| `_work/cosmic_blob.txt` | `88296e78fdb03da5e55a97690bd4ac0fe756a396` |
| `_work/blueyellow_attack.py` | `9a6ee9c1fad624a748c5c1681052fb3236db49ce` |

The PR changed 42 paths. The PR is open and unmerged in the fetched metadata.

## Reproduction A — known VIC sample

Inputs:
- Numeric stream: the 149-digit `num` constant in `_work/cb2.py`.
- Alphabet: `FUBCDORA.LETHINGKYMVPS.JQZXW`.
- Escape digits: 1 and 4.
- Decoder logic: same top-row and two escaped-row construction and left-to-right parsing as `cb2.py`.

Observed output (91 characters):

```
INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE
```

Result: **PASS**. This confirms the checkerboard implementation reproduces the already-known Phase 3.2.2 text. It does not prove that the same alphabet/mapping/escape interpretation applies to the SalPhaseIon endgame.

## Reproduction B — joint attack audit

The PR's `joint_attack.py`:
- Reads two local Base64 OpenSSL blobs: `salphaseion_blob.txt` and `cosmic_blob.txt`.
- Uses PyCryptodome AES-CBC and a SHA-256 EVP_BytesToKey-style derivation.
- Enumerates 16 keyword/seed-derived alphabets (including the Phase 3.2.2 alphabet), two a–i mappings, three fixed escape pairs `(1,4)`, `(2,5)`, `(0,4)`, three transposition variants, and three over-encryption choices.
- For each decoded form, tries six text normalizations and both SHA-256-hex and raw text as the AES passphrase.
- Uses valid PKCS#7 padding plus >85% printable bytes as a screening oracle.

Limitations / audit notes:
1. The search is deliberately bounded. It does not cover arbitrary 26-letter checkerboard alphabets, all digit mappings, all escape pairs, all possible transpositions, or all possible over-encryption rules.
2. The printable-plaintext test is only a candidate filter. Any hit must pass full downstream structure and address/key verification.
3. The source code does not itself establish that the proposed VIC pipeline is the intended SalPhaseIon interpretation.
4. `blueyellow_attack.py` contains a hard-coded Windows absolute path (`D:\\tmp\\gsmgio-5btc-puzzle\\ChatExport\\files\\cd.b64.txt`), so that script is not portable as committed. The joint attack uses relative blob paths but still needs to be run from a directory containing both files.
5. The runtime check confirms the original script's own form count and no-hit output. It does not independently prove that every generated form is unique, that every plausible clue-grounded mapping is included, or that the printable/padding criterion is a valid final puzzle verifier.

## Next reproducibility steps

1. Use a clean Python virtual environment and install the PR's declared dependency (at minimum `pycryptodome`); record Python and package versions.
2. Place the exact two blob files beside `joint_attack.py` and record their SHA-256 hashes.
3. Run `python joint_attack.py` unmodified and capture stdout, wall time, and exit status.
4. Independently recompute the number of unique decoded strings and normalized answer forms; distinguish loop iterations from unique forms.
5. Add negative tests for malformed padding, non-printable false positives, and exact known-positive test vectors.
6. If a hit occurs, continue through the full expected artifact chain. Do not report a solution based on padding/printability alone.

## Current disposition

**P0 partially complete.** Both the known VIC vector and the original 4,904-form / zero-hit execution now pass on the pinned inputs in GitHub Actions. The search is finite and bounded; independent parameter-coverage review remains open. Keep the puzzle status unsolved.

## Runtime reproduction — GitHub Actions

- **Run:** [#51568727345](https://github.com/mardll/gsmg-research-hub/actions/runs/51568727345)
- **Runner:** Ubuntu 26.04, CPython 3.12.16, PyCryptodome 3.23.0.
- **Input source:** exact PR head `2c97f4472bda49f983f3b2fb3da454e665d57e6e`; all four source/blob Git blob IDs were checked before execution.
- **Known-vector step:** PASS; expected 91-character phase 3.2.2 plaintext and `decoder OK`.
- **Original joint script:** PASS as a completed run; `decode_forms_tested=4904`, `reported_solved_hits=0`.
- **Artifact:** [pr93-reproduction.zip](https://github.com/mardll/gsmg-research-hub/actions/runs/51568727345/artifacts/17760766492), SHA-256 `bff72d3fb951466464be60980779d22e21cd0ad45892fe20ea01845ed3684837`.
- **Scope limit:** confirms the bounded script's reported output only. It is not proof that alternative alphabets, mappings, escapes, transforms, or final-gate interpretations are impossible.

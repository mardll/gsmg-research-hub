# PR #93 — Independent Reproduction and Deep Audit

Date: 2026-12-24  
Reviewer: ChatGPT  
Source PR: https://github.com/puzzlehunt/gsmgio-5btc-puzzle/pull/93  
Pinned PR head: 2c97f4472bda49f983f3b2fb3da454e665d57e6e

## Executive result

- **Known Phase 3.2.2 VIC/straddling-checkerboard vector: PASS.** The published 149-digit sample, alphabet FUBCDORA.LETHINGKYMVPS.JQZXW, and escape digits 1/4 reproduce the 91-character message:
  INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE
- **Original joint AES script: runtime executed in CI.** GitHub Actions run [51526572724](https://github.com/mardll/gsmg-research-hub/actions/runs/51526572724) completed all four jobs successfully. The P0 job installed Python 3.12 / PyCryptodome 3.23.0, fetched the four immutable inputs, verified their Git blob IDs, reproduced the known vector, and ran the original joint_attack.py unchanged. The count parser found its normal completion marker and uploaded the run log/artifacts.
- **Independent enumeration count: PASS.** A separate standard-library-only mirror of the candidate-generation and normalization logic produces 1,440 decoded outputs and 4,904 distinct normalized forms, with zero repeated decoded answers and zero repeated normalized forms. The exact dimensions and count assertions are captured in tools/audit_pr93_enumeration.py.
- **AES screening hits: 0.** In run [51528701555](https://github.com/mardll/gsmg-research-hub/actions/runs/51528701555), the unmodified script printed `done. tested 4904 decode-forms against AES. (no SOLVED line above = no hit)`. The workflow count parser independently logged `decode_forms_tested = 4904` and `reported_solved_hits = 0`. The P0 job passed. This is a zero-hit result only for the script's bounded AES screen, not proof that other interpretations fail. A subsequent run checks the corrected summary-writing step.
- **No private key or puzzle solution has been found.**

## Immutable source artifacts

Fetched from PR head 2c97f4472bda49f983f3b2fb3da454e665d57e6e:

| File | Git blob SHA |
|---|---|
| _work/cb2.py | cbf24a9b5e14e59a28621576e00cbaa17edbe2a4 |
| _work/joint_attack.py | 615bb7ef0dd0e6a922ffdb990bfa8fac53b36802 |
| _work/salphaseion_blob.txt | 67163fb3c398f3b854a06c2dc656bdeb09054561 |
| _work/cosmic_blob.txt | 88296e78fdb03da5e55a97690bd4ac0fe756a396 |
| _work/blueyellow_attack.py | 9a6ee9c1fad624a748c5c1681052fb3236db49ce |

The joint attack uses the first four files above. The blue/yellow script has a separate portability problem: a hard-coded Windows absolute path.

## Reproduction A — known VIC vector

Inputs:
- Numeric stream: the 149-digit num constant in _work/cb2.py.
- Alphabet: FUBCDORA.LETHINGKYMVPS.JQZXW.
- Escape digits: 1 and 4.
- Decoder: the published two-row straddling-checkerboard construction and left-to-right parser.

Observed output (91 characters):

```
INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE
```

Result: **PASS**. This validates the checkerboard implementation against its known Phase 3.2.2 sample. It does not prove this exact mapping is the intended SalPhaseIon endgame interpretation.

## Reproduction B — exact joint AES execution

The run used:
- Python 3.12 on ubuntu-latest.
- pycryptodome==3.23.0.
- Pinned PR #93 commit and the four source/blob Git object hashes listed above.
- python joint_attack.py unmodified from the directory containing both blob files.

The workflow completed the command's normal done. tested ... decode-forms marker and successfully parsed the tested-form count. Run artifacts include the original stdout and a run-counts.txt file. A follow-up workflow change makes the hit count explicit in the job summary so the negative result can be independently read without downloading the archive.

## Independent enumeration audit

The independent mirror in tools/audit_pr93_enumeration.py is pinned to the source commit and script blob above. It reproduces candidate generation, not the AES cryptographic check.

| Dimension | Enumerated values |
|---|---:|
| Checkerboard alphabets | 16 |
| a–i digit mappings | 2 |
| Transposition variants | 3 |
| Over-encryption branches | 3 |
| Moduli | 1 for none; 2 each for the two over-encryption streams |
| Fixed escape pairs | 3 |

Results:

| Measure | Independent result |
|---|---:|
| Decoded candidate outputs | 1,440 |
| Outputs containing unknown symbols and skipped | 0 |
| Normalization forms per output | 1,012 outputs × 4; 428 outputs × 2 |
| Total normalized forms tested | 4,904 |
| Unique decoded answers | 1,440 |
| Unique normalized forms | 4,904 |
| Duplicate decoded answers | 0 |
| Duplicate normalized forms | 0 |

Therefore, in this exact source version, **4,904 is a distinct normalized-form count**, not merely a loop-iteration count inflated by duplicate candidates. The count is reproducible independently. It still represents only the explicitly listed finite search space.

## AES verifier audit — important limitations

The upstream joint_attack.py:
- Parses OpenSSL-style Base64 blobs by taking bytes 8–15 as salt and bytes 16 onward as ciphertext.
- Derives an AES-256 key and IV with a SHA-256 EVP_BytesToKey-style loop.
- Uses AES-CBC.
- Tries SHA-256(answer)-hex and raw answer as the passphrase string.
- Accepts a candidate only when PKCS#7 padding is valid and more than 85% of plaintext bytes are printable.

This is a useful **screening oracle**, not complete solution verification. Specifically:

1. The script does not assert the Salted__ envelope marker or validate ciphertext block alignment before slicing/decryption.
2. Only the SHA-256 EVP derivation path is tested in this joint sweep. Other digest/KDF interpretations are outside its scope.
3. Only two passphrase forms are tried for each normalized text form: SHA-256 hex and raw text.
4. The plaintext check is structural only (padding + printability). It does not validate a documented plaintext grammar, downstream key derivation, WIF, or the published target address.
5. The checkerboard search is limited to 16 keyword/seed alphabets, two a–i mappings, three transpositions, three over-encryption branches, and three fixed escape pairs. It is not exhaustive over arbitrary alphabets or transformations.
6. The use of a Python set for answer forms makes iteration order unspecified. Counts are stable, but hit ordering would not be deterministic if a candidate were found.
7. The function returns the first blob that passes its screen for a given tested form; a future verifier should record all blob/passphrase combinations rather than stopping at the first.
8. A valid padding/printability match must never be reported as a solved key. It requires the full expected derivation and address match.

## Current disposition

**P0 partially complete.** The known vector passes, the exact original joint script runs in CI, and the 4,904 distinct normalized forms have been independently reproduced. The exact AES screening-hit count must be read from the new CI summary before closing the reproduction claim. A passing CI job validates execution, not the puzzle's solvability or completeness of the search.

Next: review the visible count summary, add defensive blob/KDF known-vector tests, and require full downstream key/address validation for any future candidate.

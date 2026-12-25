# P2 — Naddiseo Fork Substantive Review (Initial)

Date: 2026-12-24
Reviewer: ChatGPT
Source: https://github.com/Naddiseo/gsmgio-5btc-puzzle
Default branch: `master`

## Scope and provenance

Reviewed the fork README, the `unverified/` index and its five listed notes, the phase 2/3 text artifacts, and the public file tree. Relevant source identifiers:

- README.md blob: `ff1a4f0afefb032d5aa45e5af9d1a31160d3b1a6`
- unverified/README.md: `18b0bbd9c79de17bade813c62ee33f0ee5025281`
- unverified/11110.md: `e6ee149611b63ab4d97da19a38a82e0925659568`
- unverified/phase0_fefefe_parity.md: `7353691c49f9e6727d631f77793876b508ce9d7f`
- unverified/phase0_yellow_blue_counts.md: `ad1b59aa3c70dc545be2cb789572a404e132d88b`
- unverified/phase3.2_1141.md: `825c5abb51a454767aaa396d4c32ef3aebe42e83`
- unverified/sample_3.2_attempt_1.md: `22438b712e8768416c9615431ecdf092a0dd3e29`

The recursive tree was not truncated. The earlier automated inventory selected 17 source files; this review inspected the README and unverified index/notes plus the corresponding published phase text snippets.

## Claim-by-claim disposition

| Fork item | Fork's own status | Comparison with hub | Disposition |
|---|---|---|---|
| `11110` / EO11110 | Pattern observation from bit substrings and 0xfe; not a demonstrated endgame derivation | The value `11110` is already documented as Phase 2.2 part 5 in the community walkthrough and hub context | Not a new lead; no reproducible bridge to SalPhaseIon key |
| Yellow/Blue counts | Note says 9/15 counts restate low bits in the URL | Existing hub work already treats Yellow/Blue and prime hints as clue families requiring a non-textual object interpretation | Speculative/redundant; no candidate or verification |
| `fefefe` parity | Claims parity gives 42 and says the 104 half does not hold | No independently verified derivation to a puzzle output or address | Unverified observation only |
| EBCDIC 1141 slice | Proposes `sha256(s[1141:x])` as AES key; note explicitly says nothing found | EBCDIC 1141 is already the documented Phase 3.2 initial decoding convention; this proposed slice does not supply a password or valid plaintext | Rejected as a lead pending a verifiable positive vector |
| Sample AES attempt | Placeholder only | No evidence | No useful result |

## Useful methodological signal

The fork README explicitly warns that a decryption without verifiable output structure is indistinguishable from failure, and says speculative/LLM-generated solution claims should remain in `unverified/`. This is consistent with the hub's requirement that AES padding or printable output alone is never accepted as a solution.

## Notebook-level review and fresh public leads

The current `master` tree was checked without truncation. The four large notebooks were sampled for code, outputs, and endgame terms; their immutable Git blob IDs are:

| Notebook | Blob ID | Size |
|---|---|---:|
| `phase2.ipynb` | `4466829346b36985a0fc072466e189b6c2ba55cd` | 3,739,609 B |
| `phase3.2.ipynb` | `b17a0c00a7d3fbfa5e01d3745f765cddec8b3953` | 1,754,587 B |
| `salphaseion.ipynb` | `242cccd7a30af797c6ff811ba051021e65616766` | 85,624 B |
| `decentraland.ipynb` | `4bf7362638c01468dd9a8feb02c4e2db839a2866` | 1,152,695 B |

Additional relevant notebook/source observations:

- `salphaseion.ipynb` preserves the 91-letter DBBI stream, the 570-character FAED stream, the readable labels `matrixsumlist`, `enter`, `lastwordsbeforearchichoice`, `thispassword`, and the `shabef...` wrappers. It establishes the data and labels, not the missing operation that maps DBBI/FAED to the final AES password.
- `phase3.2.ipynb` includes the Architect instruction to return to source codes, reinsert prime basics, and select from multiple cipher/encryption/password combinations. It does not produce a verified SalPhaseIon or prize-key output in the reviewed cells.
- `phase2.ipynb` records earlier solved-phase material and is useful for controls; no new independently verified endgame key emerged from the relevant cells sampled.
- `decentraland.ipynb` is a large exploratory notebook, but no reproducible bridge from its reviewed material to the published target address was identified.

This was a targeted notebook review, not a complete line-by-line re-execution of every cell. The public notebook outputs are not all deterministic or self-contained, and no new candidate is accepted merely because a cell shows readable output.

### Issue #115: FAED -> BYTENPHASE

Issue [#115](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/115) proposes a concrete FAED transformation. The new script `tools/audit_issue115_bytenphase.py` independently reproduces the 570-character source hash, 9-letter grouping, A=1..I=9 sum modulo 26, period-12 Vigenère subtraction, alternating-stream XOR, Base32 encoding, and 6×5 spiral. It reproduces:

```
BYTENPHASEGBDOEL4YJKSVTML2KSDB
```

The formula in the issue has a period-11 typo; the displayed result requires the 12-character key `THEPROBLEMIS` to repeat with period 12. Even with the first three plaintext letters `YIN` and the first ten spiral letters `BYTENPHASE` fixed, there are **43,680** compatible 12-letter keys and **43,680 distinct 20-symbol tails**. Therefore this is reproducible arithmetic but not a unique key or plaintext. See [ISSUE115_BYTENPHASE_AUDIT.md](./ISSUE115_BYTENPHASE_AUDIT.md).

The follow-on research repository [AppleLamps/GSMG-CLEAN](https://github.com/AppleLamps/GSMG-CLEAN) has a detailed 2026-09-14 FAED test report covering 2,519,424 affine/Hill constructions plus other explicitly bounded models, with no recovered FAED text. Those negative tests do not include Issue #115's later BYTENPHASE hypothesis and do not exclude all possible ciphers.

### Issue #115 tail-to-AES follow-up

Every one of the 43,680 distinct 20-symbol tails generated by the constrained BYTENPHASE model was tested against both pinned public AES blobs. The matrix covered raw and SHA256-hex passphrases with EVP-MD5 and EVP-SHA256: 349,440 AES-CBC trials.

There were 1,389 PKCS#7-valid outputs (702 SalPhaseIon; 687 Cosmic), but their printable-byte fraction peaked at only 54.43%; none reached 70%, let alone the upstream PR #93 threshold of >85%. No WIF/hex key encoded in plaintext and no aligned scalar from the short SalPhaseIon plaintext derived the prize P2PKH address. The target match count was zero. All valid-padding records are preserved in the run artifact.

CI: [run 51532254333](https://github.com/mardll/gsmg-research-hub/actions/runs/51532254333); artifact: [naddiseo-fork-audit.zip](https://github.com/mardll/gsmg-research-hub/actions/runs/51532254333/artifacts/17745333596). Script: `tools/sweep_issue115_tails.py`.

### Full-spiral candidate expansion

The AES follow-up was broadened to include both the 20-symbol tail and its full 30-symbol `BYTENPHASE...` output for each of the 43,680 compatible keys. Total search: 87,360 candidate texts × two public blobs × two passphrase forms × two EVP digests = **698,880 AES trials**.

Result: 2,858 padding-valid outputs, max printable fraction 55.70%, none at or above 60%, none passing the >85% printable screen, and zero prize-address matches. See [CI run 51533023667](https://github.com/mardll/gsmg-research-hub/actions/runs/51533023667) and [artifact](https://github.com/mardll/gsmg-research-hub/actions/runs/51533023667/artifacts/17746610760).

### Final Blob 322 and all direct FAED intermediates

The latest run finally tested this FAED-derived family against the actual unresolved terminal blob, not just the SalPhaseIon and Cosmic side blobs. Blob 322 was extracted from the pinned Naddiseo `phase3.2.ipynb` (commit `9e61693404ef74e8e681598116d371924f399ffa`; notebook blob `b17a0c00a7d3fbfa5e01d3745f765cddec8b3953`). Its decoded SHA-256 matched `291dfd6f3e759ec2e272b35a00c24907da70c3e7a9291b4c13605c7b0b4f3de9`, with salt `b45a5e3d827593ca` and 80 ciphertext bytes.

The expanded candidate family included 349,441 unique direct objects: grouped sums, the 63-letter Vigenère plaintext, the post-`YIN` text, both alternating streams, raw and packed 5-bit XOR values, the full 30-symbol spiral, and the 20-symbol tail. These were tested as raw and SHA256-hex passwords under EVP-MD5 and EVP-SHA256. The two spiral forms also faced the side blobs.

- **Total:** 2,096,644 AES trials.
- **Known-positive control:** raw five-token password + EVP-MD5 reproduced the 79-byte SalPhaseIon control plaintext and published SHA-256.
- **PKCS#7-valid outputs:** 8,326 overall; 5,468 against Blob 322.
- **Maximum printable fraction:** 58.23% overall and for Blob 322; 0 outputs at or above 60%, 0 at the >85% screen.
- **Prize-address checks:** 0 matches, including WIF/hex encodings and sliding 32-byte windows in the short terminal plaintexts.

The result is a bounded negative for these direct FAED outputs and exact KDF/password choices, not proof that every possible final-stage interpretation has been exhausted. All records are in [CI run 51535707779](https://github.com/mardll/gsmg-research-hub/actions/runs/51535707779) and [its artifact](https://github.com/mardll/gsmg-research-hub/actions/runs/51535707779/artifacts/17747872301). The four workflow jobs passed.

## Updated disposition

The Naddiseo notebook sample and Issue #115 lead are now recorded. The FAED family and direct intermediates have been checked against the actual final Blob 322 with a positive AES control; no readable plaintext or prize key was found. Keep P2 open because the FAED transform is not independently justified and the creator's cipher/encryption/password recipe remains incomplete.

## What is not established

- No fork note reviewed provides a reproducible SalPhaseIon password, a verified plaintext structure, a valid Third Door preimage, or a private key.
- The inventory/keyword scanner is a discovery aid, not a full semantic audit of every notebook cell or image.
- The targeted notebook review sampled relevant cells and outputs; it did not re-execute every notebook cell or independently reproduce every notebook experiment.
- This report does not independently re-run every experiment described in the fork.
- No private key or puzzle solution found.

## Follow-up

The most valuable remaining P2 work is to derive an independently justified continuation from the 20-symbol FAED tail (or find a clue that disproves the Issue #115 pipeline), while reviewing the remaining notebook cells only where they can supply a testable transformation.

## Disposition

Targeted substantive review complete: Issue #115's arithmetic is reproducible, but its key is underdetermined (43,680 compatible keys). No new verified lead. Keep Issue #3 open.

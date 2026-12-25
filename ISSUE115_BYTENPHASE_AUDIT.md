# Issue #115 — Independent audit of the FAED “BYTENPHASE” lead

Date: 2026-12-24  
External discussion: https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/115  
FAED reference copy: https://github.com/AppleLamps/GSMG-CLEAN/blob/main/data/FAED_570.txt

## Executive result

The published arithmetic is reproducible, with one correction: the repeating Vigenère key `THEPROBLEMIS` has **12** letters, and its period-12 use produces the claimed `YIN` prefix and the 30-symbol spiral output:

```
BYTENPHASEGBDOEL4YJKSVTML2KSDB
```

But the visible prefix does not determine the key or the remaining data uniquely. An independent constraint enumeration finds **43,680** compatible 12-letter keys, each yielding a different 20-symbol tail. The result is therefore a reproducible, interesting lead—not a recovered password or plaintext.

## Source data

- Repository: `AppleLamps/GSMG-CLEAN`.
- File: `data/FAED_570.txt`.
- The file has a trailing newline; the data itself is 570 lowercase characters in alphabet `a..i`.
- SHA-256 of the exact 570-character data (newline excluded): `066191b4aafc114fbca7f0d168382f40129c4ff18490375b689741081d5ef3c2`.

The 570-character stream is also present in the Naddiseo SalPhaseIon notebook. The script in this repository pins the exact 570-character sequence and asserts its length and hash.

## Reproduced transformation

1. Remove the leading three characters `FAE`, leaving 567 characters.
2. Group the remaining stream into 63 consecutive groups of nine.
3. Map `A=1,ldots,I=9`, sum each group, and reduce modulo 26 (remainder 0 maps to A).
4. This produces:

```
RPRRUAVBQMTOLVAZUUVXKNXXPIPDEZSSIEELUSODWOCXFSBYOGZAETLSEOKNAIJ
```

5. Subtract the repeating Vigenère key `THEPROBLEMIS` with **period 12**:

```
YINCDMUQMALWSOWKDGUMGBPFWBLONLRHESWTBLKOFABMBGTGVZVLNFKHACCVHBF
```

The period-11 alternative (as written in one formula in the issue) produces a different string and does not reproduce the reported result. The key itself is 12 characters, so period 12 is the internally consistent reading.

6. Remove the initial `YIN`. Split the remaining 60 letters into alternating streams A and B (30 letters each); map A=0..25 and B=0..25; XOR each pair. These XOR values range from 0 to 31.
7. Encode the 30 values with the Base32 alphabet `A..Z, 2..7`, fill a 6×5 matrix row-major, and read the stated down-left / bottom / up-right / top inward spiral.

This reproduces the matrix:

```
B Y 4 L E
Y J S K O
T K D 2 D
E S B L B
N V T M G
P H A S E
```

and the spiral output:

```
BYTENPHASEGBDOEL4YJKSVTML2KSDB
```

The final 20 symbols are `GBDOEL4YJKSVTML2KSDB`.

## Independent key-ambiguity calculation

The first three plaintext letters `YIN` fix key positions 0–2. Requiring the first ten spiral characters to equal `BYTENPHASE` constrains six pairs of the remaining repeating-key positions. An independent pair-by-pair enumeration finds:

| Key-position pair | Compatible assignments |
|---|---:|
| (1,2) | 1 |
| (3,4) | 26 |
| (5,6) | 20 |
| (7,8) | 7 |
| (9,10) | 12 |
| (11,0) | 1 |
| **Total** | **43,680** |

`26 × 20 × 7 × 12 = 43,680`.

All 43,680 compatible keys were enumerated. Every one preserves the `YIN` prefix and `BYTENPHASE` spiral prefix, but all 43,680 produce a **different** 20-symbol tail. The key `THEPROBLEMIS` is one member of this family; the prefix alone does not select it.

## What the remaining symbols establish

The default 20-symbol tail is:

```
GBDOEL4YJKSVTML2KSDB
```

That is 100 bits when interpreted as 20 Base32 values. It can be grouped into 12 complete bytes plus a residual 4-bit nibble; the complete first 96 bits are `3046e22f984aa559b17a5486`, with residual bits `0001`.

No independently justified rule has yet been demonstrated for:
- choosing the 12-letter key `THEPROBLEMIS` rather than one of the other 43,679 compatible keys;
- why `FAE` must be discarded instead of transformed or retained;
- why the nine-letter grouping and this particular 6×5 spiral are the intended operations;
- how the 100-bit tail should be turned into a password, key, or next-stage input.

## Bounded AES follow-up against both published blobs

After reproducing the 43,680-tail family, every distinct 20-symbol tail was tested against the immutable SalPhaseIon and Cosmic Duality blobs from PR #93's pinned source commit.

The exact test matrix was:

- 43,680 unique tail strings.
- Two passphrase forms: raw UTF-8 tail, and `SHA256(tail).hexdigest()` as ASCII.
- Two OpenSSL-style EVP_BytesToKey digests: MD5 and SHA-256.
- Two blobs: SalPhaseIon (96 decoded bytes) and Cosmic Duality (1,364 decoded bytes).
- Cipher: AES-256-CBC; accept only structurally valid PKCS#7 unpadding before further inspection.

Total: **349,440 AES trials**.

CI run [51532254333](https://github.com/mardll/gsmg-research-hub/actions/runs/51532254333) passed all four jobs, including the tail sweep. The output artifact is [naddiseo-fork-audit.zip](https://github.com/mardll/gsmg-research-hub/actions/runs/51532254333/artifacts/17745333596).

| Blob / passphrase / KDF | Padding-valid |
|---|---:|
| Cosmic / raw / MD5 | 158 |
| Cosmic / raw / SHA-256 | 172 |
| Cosmic / SHA256-hex / MD5 | 176 |
| Cosmic / SHA256-hex / SHA-256 | 181 |
| SalPhaseIon / raw / MD5 | 171 |
| SalPhaseIon / raw / SHA-256 | 177 |
| SalPhaseIon / SHA256-hex / MD5 | 174 |
| SalPhaseIon / SHA256-hex / SHA-256 | 180 |
| **Total** | **1,389** |

The 1,389 padding-valid plaintexts were retained in the artifact and inspected for printable structure and recognizable key encodings. Results:

- Maximum printable-byte fraction: **54.43%**.
- Number with at least 70% printable bytes: **0**.
- Number meeting the PR #93 screening threshold (>85% printable): **0**.
- WIF / 64-hex private-key address candidates found: none.
- Aligned 32-byte fields in the short SalPhaseIon output were also checked against both compressed and uncompressed P2PKH derivation: no match.
- Published prize-address matches: **0**.

The 1,389 padding passes are consistent with random false positives in a 349,440-trial AES-CBC sweep; none has a plaintext structure that supports interpreting it as a hit. This is a bounded negative result for these exact tail/password/KDF/blob choices. It does not cover alternate encodings of the 100-bit remainder, other transforms, or other independent clues.

## Expanded search including the full 30-symbol spiral

The follow-up also tested the entire 30-symbol output for each compatible key, not just the 20-symbol tail. The candidate family therefore contains:

- 43,680 distinct 20-symbol tails.
- 43,680 corresponding distinct full outputs beginning `BYTENPHASE`.
- 87,360 candidate texts total.

Each candidate was tested against both public blobs using raw UTF-8 and SHA256-hex password forms under EVP-MD5 and EVP-SHA256. This produced **698,880 AES trials**.

CI run [51533023667](https://github.com/mardll/gsmg-research-hub/actions/runs/51533023667) passed all four jobs. Its [complete audit artifact](https://github.com/mardll/gsmg-research-hub/actions/runs/51533023667/artifacts/17746610760) retains all 2,858 padding-valid records.

| Measure | Result |
|---|---:|
| Candidate texts | 87,360 |
| AES trials | 698,880 |
| PKCS#7-valid outputs | 2,858 |
| Padding-valid tails | 1,389 |
| Padding-valid full spirals | 1,469 |
| SalPhaseIon padding-valid | 1,444 |
| Cosmic padding-valid | 1,414 |
| Maximum printable fraction | 55.70% |
| Outputs with at least 60% printable bytes | 0 |
| Outputs meeting >85% printable screen | 0 |
| Prize P2PKH address matches | 0 |

The additional full-spiral results do not reveal a stronger lead. The highest printable fraction among all 2,858 outputs is 55.70%, well below both the 60% diagnostic threshold and the earlier PR #93 >85% screen. As before, padding validity alone is expected in random AES-CBC trials and is not evidence of a password.

## Final Blob 322 and direct-intermediate sweep

The earlier sections tested only the SalPhaseIon and Cosmic side blobs. This follow-up is the first run of the Issue #115 FAED-derived candidate family against the actual sealed Phase 3.2.2 terminal blob (Blob 322).

### Immutable terminal source and positive control

- Notebook: `Naddiseo/gsmgio-5btc-puzzle/phase3.2.ipynb`.
- Pinned repository commit: `9e61693404ef74e8e681598116d371924f399ffa`.
- Notebook Git blob ID: `b17a0c00a7d3fbfa5e01d3745f765cddec8b3953`.
- The extractor identifies the one Base64 block following “The AES in question is”, then validates:
  - OpenSSL marker: `Salted__`
  - salt: `b45a5e3d827593ca`
  - decoded envelope length: 96 bytes
  - ciphertext length: 80 bytes
  - SHA-256 of decoded envelope: `291dfd6f3e759ec2e272b35a00c24907da70c3e7a9291b4c13605c7b0b4f3de9`
- Before candidate tests, a known-positive control decrypted the small SalPhaseIon blob using the raw five-token password and EVP-MD5. It reproduced the 79-byte plaintext with SHA-256 `1449a2178eea7c0e3fabac8c1ad2afa294be4fc1800c594a025a056e88c626bf`.

This confirms the AES/KDF harness against a known opened blob before interpreting any negative result for Blob 322.

### Candidate space

The sweep generated all 43,680 compatible key variants and tested these nine direct objects from the FAED pipeline:

| Candidate representation | Unique candidates |
|---|---:|
| Grouped 9-letter sums (fixed intermediate) | 1 |
| Vigenère plaintext, 63 letters | 43,680 |
| Plaintext after removing `YIN`, 60 letters | 43,680 |
| Alternating stream A, 30 letters | 43,680 |
| Alternating stream B, 30 letters | 43,680 |
| XOR values as 30 raw bytes | 43,680 |
| XOR values packed as 5-bit symbols | 43,680 |
| Full `BYTENPHASE...` spiral, 30 symbols | 43,680 |
| 20-symbol spiral tail | 43,680 |
| **Total** | **349,441** |

For every object the run tested raw bytes and SHA256-hexdigest ASCII passwords under EVP-MD5 and EVP-SHA256. The 20-symbol tail and full 30-symbol spiral were also checked against the two side blobs; the other intermediate objects were checked against Blob 322 only.

Total: **2,096,644 AES-256-CBC trials**.

### Results

CI run [51535707779](https://github.com/mardll/gsmg-research-hub/actions/runs/51535707779) completed successfully with all four jobs passing. The [full artifact](https://github.com/mardll/gsmg-research-hub/actions/runs/51535707779/artifacts/17747872301) contains the candidate-count breakdown and every padding-valid plaintext record.

| Blob | PKCS#7-valid outputs | Maximum printable fraction |
|---|---:|---:|
| SalPhaseIon side blob | 1,444 | 55.70% |
| Cosmic side blob | 1,414 | 42.65% |
| **Final Blob 322** | **5,468** | **58.23%** |
| **All blobs** | **8,326** | **58.23%** |

For Blob 322, the padding-valid counts by candidate type were: tail 645; full spiral 682; Vigenère plaintext 667; post-`YIN` text 724; stream A 661; stream B 687; raw XOR bytes 685; packed 5-bit XOR bytes 717; and the fixed grouped-sums string 0.

Across all 8,326 padding-valid outputs:
- Maximum printable fraction: **58.23%**.
- Outputs with at least 60% printable bytes: **0**.
- Outputs meeting the PR #93 >85% printable screen: **0**.
- Recognized WIF / 64-hex private-key encodings matching the prize address: **0**.
- Sliding 32-byte windows in short SalPhaseIon and Blob 322 plaintexts checked against compressed and uncompressed P2PKH derivation: **0 prize-address matches**.

The maximum printable fraction for the terminal blob is still below 60%. The 5,468 terminal padding passes therefore do not constitute candidate plaintext hits; valid CBC padding occurs by chance in large sweeps. The positive control passed, the terminal envelope hash matched its pinned source, and the target-address checks found no prize key.

### Exact scope and limitations

This excludes only these 349,441 direct FAED intermediate objects, with raw and SHA256-hex password forms, EVP-MD5/SHA256, AES-256-CBC, against the pinned blobs. It does not exclude another cipher family, an additional transform, a different encoding/padding of the 5-bit data, or a source-supported seven-password combination not represented in these direct outputs. No private key or plaintext solution was found.

Reproduce in CI with `tools/extract_blob322.py` and `tools/sweep_issue115_tails.py`.
## Disposition

**Reproducible but unverified lead; bounded Blob 322 tests are now negative.** Preserve this derivation as a candidate-generation hypothesis, but do not treat `BYTENPHASE`, its tail, or any of the tested intermediate representations as a password. The next useful step is an independent clue that justifies or replaces the FAED transformation, or supplies the missing cipher/encryption/password relation described by Phase 3.2.2.

Reproduce:

```bash
python tools/audit_issue115_bytenphase.py
```

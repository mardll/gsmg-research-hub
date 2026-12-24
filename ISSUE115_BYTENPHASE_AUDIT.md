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

## Disposition

**Reproducible but unverified lead.** Preserve this derivation because the output prefix is a concrete result worth tracking. Do not treat `BYTENPHASE` or the default tail as a verified SalPhaseIon password. The next useful step is to find an independent puzzle clue that fixes the FAE handling, matrix geometry, and the remaining 20 symbols before expanding another AES candidate search.

Reproduce:

```bash
python tools/audit_issue115_bytenphase.py
```

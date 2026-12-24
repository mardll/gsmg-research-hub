# Issue #108 — Independent audit of the two-character SalPhaseIon blob claim

Date: 2026-12-24  
External claim: https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/108  
Disputed downstream chain: https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/68  
Related retraction: https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/104

## Result in one paragraph

The claimed password and binary output are reproducible from the public pinned SalPhaseIon blob using the raw concatenated passphrase and EVP-MD5. The 79-byte output splits exactly into the three published byte strings, and its first 32 bytes decode to the reported WIF private scalar. However, **this does not verify the claimed solution chain**: the derived uncompressed P2PKH address is `1GKJzHQkgTBwwEGeXetsTMDoUzvwzs9yb4`, not either published prize address; the WIF relationship points back to the disputed Issue #68 chain; and no independently reproduced path from these bytes reaches the official prize public key/address. The public pinned blob already contained the characters called “corrections,” before Issue #108 was opened.

## Immutable public input

- Source: `puzzlehunt/gsmgio-5btc-puzzle` commit `2c97f4472bda49f983f3b2fb3da454e665d57e6e`.
- Commit date: 2026-06-13.
- File: `_work/salphaseion_blob.txt`.
- Git blob ID: `67163fb3c398f3b854a06c2dc656bdeb09054561`.
- Decoded envelope: 96 bytes, `Salted__`, salt `3ab585348552415d`.
- SHA-256 of decoded 96-byte envelope: `9e2831e1b34b5f34796df47ccaf6530d48d371c61a6bff84d60db1064fa7a258`.
- Its Base64 characters at zero-based positions 18 and 51 are already `J` and `s`. Issue #108 was opened on 2026-08-27, more than two months after this pinned public copy.

This statement is deliberately narrow: it proves that the pinned public artifact already contains J/s; it does not prove what a different live-page rendering showed at another date.

## Decryption reproduction

Passphrase exactly as submitted in Issue #108:

```
matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist
```

Parameters:
- Password bytes: raw UTF-8 concatenation (not SHA-256-hex).
- KDF: OpenSSL-style EVP_BytesToKey with MD5.
- Cipher: AES-256-CBC.
- PKCS#7 padding: one byte (`01`).
- Plaintext length: 79 bytes.
- Plaintext SHA-256: `1449a2178eea7c0e3fabac8c1ad2afa294be4fc1800c594a025a056e88c626bf`.

The output matches the three byte strings reported in Issue #108:

| Segment | Length | Value |
|---|---:|---|
| K_C1 | 32 bytes | `9fa9db91a9dee0e38b93694ec874630b30f32f33671987543b1cf913f4746439` |
| K_C2 | 32 bytes | `1517389608d55021dc436b66ec513a617c4f14cb0fed4708b535641a6dfe8210` |
| E_C | 15 bytes | `38d4f4c90cb45fdfc8cff50d0ed1c5` |

This is a faithful reproduction of a binary decryption, not proof that the three chosen field names or their downstream roles are intended.

## Two-character search audit

The independent script varies all 64 Base64 alphabet characters at each of the two claimed positions (18 and 51), holding the other characters, password, and MD5 KDF fixed: **4,096 variants**.

Observed:
- 64 variants pass PKCS#7.
- All 64 passing variants have position 18 = `J`.
- Position 51 may be any of the 64 Base64 characters and still passes PKCS#7.
- Across those 64 padding-valid variants there are 64 distinct K_C1 values, 64 distinct K_C2 values, and one unchanged E_C value.
- The `s` at position 51 is the one that makes K_C1 equal the WIF scalar quoted in Issue #108 / Issue #68.

Interpretation: position 18 is constrained by this padding check (1 of 64 choices); position 51 is **not** constrained by padding at all. The second character is selected by the claimed WIF cross-reference, not by the AES padding test. That cross-reference is not an independent validation because the WIF comes from the disputed Issue #68 chain.

## Address check

The reported WIF passes Base58Check and decodes to K_C1. Independently deriving its uncompressed public key and P2PKH address gives:

```
1GKJzHQkgTBwwEGeXetsTMDoUzvwzs9yb4
```

This is not the published prize address:

```
1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe
```

The K_C1 address need not itself be the prize address if it is merely an intermediate key. Accordingly, this check does not disprove every possible use of K_C1; it does show that the reproduced output is not the final prize key.

## Why the larger chain remains unverified

1. Issue #108 uses the WIF/chain material from Issue #68 as its principal cross-check. Naddiseo disputes that chain in the Issue #108 comments and specifically rejects the claimed Chain4 artifact as unsupported.
2. Issue #104 explicitly retracts a related 1,327-byte Cosmic Duality decrypt and its hash-as-corroboration argument. It explains why valid padding and a hash of a self-selected output are not independent proof.
3. Issue #68 itself describes the final open problem as deriving a key for the target public key; it does not exhibit a private scalar that matches the official prize address.

## Disposition

**Reproduced intermediate; not a verified solution.** Retain the raw-MD5 decryption as a reproducible candidate lead, but do not call the blob solved or treat the CADEIA chain as established. Do not use the WIF match to Issue #68 as a pass condition until the entire route independently reaches the official prize key/address.

Reproduce in CI:

```bash
python tools/audit_issue108_typo_claim.py pr93/salphaseion_blob.txt
```

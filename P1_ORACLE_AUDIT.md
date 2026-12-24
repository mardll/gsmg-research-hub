# P1 Oracle Audit — Initial Independent Review

Date: 2026-12-24
Reviewer: ChatGPT
Scope: compare local oracle behavior with the maintained upstream implementation in `floflo777/open-crypto-puzzles`.

## Sources

- Local `scripts/gsmg_lock_oracle.py`, main-branch blob: `b7964809cb8e55b54b70928f312defc977a921d1`
- Local `scripts/gsmg_third_door.py`, main-branch blob: `85f5bf8d4cff7c5a5619cfde172a2c32f0538b07`
- Upstream `1-big-prizes/gsmg-io-5btc-puzzle/tools/oracle.py`, current `main` source inspected 2026-12-24.
- Upstream docs: `analysis/leads.md`, `analysis/tested.md`, `README.md`.

## Confirmed behavior agreement

The local SalPhaseIon port and upstream implementation agree on the key public pipeline details:

- Password candidate is transformed to lowercase SHA-256 hex.
- OpenSSL `Salted__` envelope, AES-256-CBC, EVP_BytesToKey, and PKCS#7 validation.
- Both SHA-256 and MD5 derivation are tried because different puzzle blobs use different digests.
- Plaintext readings include SHA-256 of plaintext, first/last 32 bytes, SHA-256 of first 64 bytes, hex-decoded 32-byte values, and WIF-shaped Base58Check material.
- The final target check uses the escrow P2PKH address.

The local Third Door script implements the documented family of direct SHA-256, raw/padded, byte-reversed, and bit-reversed constructions and checks both compressed and uncompressed P2PKH addresses. It also guards the scalar range in `addresses_for_key`.

## Confirmed discrepancy and proposed fix

The local SalPhaseIon helper `priv_to_address_uncompressed()` previously passed every 32-byte reading to `scalar_mult()`, which reduces the integer modulo the secp256k1 group order `N`. This differs from upstream `ecdsa.SigningKey.from_string()`, which rejects private scalars outside `1 <= k < N`.

That means an invalid 32-byte reading `k >= N` could be treated as the different valid scalar `k mod N`. It is a false-positive/semantic mismatch risk, even though it has not produced a target match.

This branch changes the helper to reject non-32-byte values and values outside `[1, N-1]`, and adds self-test cases for zero, `N`, `N+1`, and a one-byte input. The change is proposed for review; it has not yet been run in a fresh CI workflow after this patch.

## CI evidence already available

The existing parallel GitHub Actions run `51500809118` passed both local self-tests under Python 3.12.16 and cryptography 45.0.3. This confirms the pre-patch test suite, not the new range-check tests. The P0 joint attack also completed its bounded 4,904-form sweep with zero reported AES hits.

## Limitations / next checks

- This is an initial source-level comparison, not a full differential test suite against every upstream code path.
- Need CI execution of the new range tests.
- Need independent vectors for invalid scalar handling, Base58Check malformed inputs, all supported WIF forms, and compressed/uncompressed address paths.
- The Third Door local self-test and existing CI pass, but the full 25.5M upstream candidate ledger is not re-run here.
- No candidate, private key, or puzzle solution was found.

## Disposition

P1 remains open pending CI validation of the proposed patch and broader differential tests. The repository workflow now includes pull-request triggers so this branch can be validated automatically. This finding is a correctness hardening item, not a new puzzle lead.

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

## What is not established

- No fork note reviewed provides a reproducible SalPhaseIon password, a verified plaintext structure, a valid Third Door preimage, or a private key.
- The inventory/keyword scanner is a discovery aid, not a full semantic audit of every notebook cell or image.
- This report does not independently re-run every experiment described in the fork.
- No private key or puzzle solution found.

## Follow-up

The most valuable remaining P2 work is a cell-by-cell audit of the large `phase2.ipynb`, `phase3.2.ipynb`, `salphaseion.ipynb`, and `decentraland.ipynb`, with comparison against the upstream tested ledger. Those files are large and were not fully reviewed in this initial pass.

## Disposition

Initial substantive review complete: no new verified lead. Keep Issue #3 open until notebook-level review is complete.

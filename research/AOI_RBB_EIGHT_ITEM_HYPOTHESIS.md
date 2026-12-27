# Aoi RBB — eight-item / Block-44 hypothesis (2026-12-27)

## Evidence and interpretation

The four sign-bearing paragraphs are the F/F/W/W paragraphs: zero-based indices 230, 231, 232, 234. Their first words are For, Fast, When, When. Their final words are activities, it, reaction, them. This yields two ordered four-item groups (heads and tails).

The public research ledger updated 2026-11-14 describes an unresolved structure as eight items in two sets of four, two ciphertext plus two plaintext per set, 44 read from left and right, and the full Block-44 private key as link. The solved Quizchain2 Block 44 is independently recorded as "good solution", with public WIF:

KzGXbUuHWqjgz2fo22ti5dy35Lz126UdXeurijEf7WDWGLqXAeif

The chapter's adjacent paragraphs 241–246 also discuss FF/WW, first four and last four words, and the phrases "Today, Satoshi's real identity" / "I recognize the signs." Those may be a separate clue chain. This experiment tests the FF/WW edge-word reading, not every possible interpretation.

## Bounded experiment

ci/aoi_eight_item_hypothesis.py:
1. Permutes each four-word group independently, and tests both group orders.
2. Applies Atbash to exactly two of four words in each group (six choices per group).
3. Tests the resulting eight-word phrase by itself.
4. Tests appending the Block-44 link as WIF or raw 32-byte private-key hex, forward or reversed.
5. Also tests the Block-44 TOMI field "good solution" before or after the link.
6. Tests separators empty, space, LF, CRLF, and CRLFCRLF.
7. Derives BIP44 indices 0–5 and compares to the live target address.

This is a hypothesis test, not a claim that the source text consists only of these words. The script preflights the Stage-One address, published index-1 WIF vector, Block-76 address, and Block-44 WIF encoding before candidate generation.

## Duplication warning

The existing aoi-rbb-44-lattice branch tests paragraph indices modulo 44. A public ledger updated 2026-11-14 already lists a "44-lattice" among closed negative families, so its novelty is uncertain. Do not count it as a new independent lead until the exact candidate construction is compared. The current run remains queued and has not produced a result.

## Scope caveat

A zero-hit result rejects only this bounded interpretation. It does not reject alternative eight-item sources or extraction rules, non-Atbash ciphers, full-chapter transforms keyed by the eight items, other link serialization conventions, or a missing 2019 draft/nonuniform text buffer.

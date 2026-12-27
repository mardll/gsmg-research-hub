# Aoi Real Big Block — clue reconstruction worksheet (2026-12-28)

## Scope and naming: keep the two Block 77 puzzles separate

There are two distinct puzzles in AoiNakamoto's history:

- **First-run Quizchain Block 77**, posted 2019-05-03 at r/bitcoinpuzzles. Its published format is eight items in two groups of four, two ciphertext and two plaintext items per group, with the second group read right-to-left; it uses the full private key from the first-run Block 44 as a link. The relevant old Block-44 WIF begins `L4VdZUD...`.
- **Quizchain2 Block 77 Stage One / Real Big Block Stage Two**, posted 2019-07-07 and 2019-07-22 respectively. Stage One is Hal Finney's Bitcointalk post and is calibrated by the known MD5/address. Stage Two is the complete Wattpad chapter `Second` (part 720888559), ultimately funded to `14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W`.

The eight-item / 44-left-right / old Block-44-link format belongs to the **May first-run puzzle**. It must not be carried into the July Real Big Block just because both puzzles use the number 77. The July 22 RBB post has no Format line, no TOMI field and no published link requirement. The prior RBB eight-item sweep was based on an unproven cross-puzzle transfer; it was cancelled and is not evidence against the target.

The chapter's own phrase "first four and last four words" is a separate clue and should not be conflated with the May eight-item format.

## Verified cryptographic mechanism and Stage One rule

The known Quizchain2 pipeline is:

1. Exact candidate UTF-8 text bytes.
2. MD5 digest (16 bytes).
3. Use those 16 bytes as BIP39 entropy to make a 12-word English mnemonic.
4. BIP39 PBKDF2-HMAC-SHA512 seed, then BIP32/BIP44 `m/44'/0'/0'/0/i`.
5. Compressed P2PKH address; the relevant confirmed index for the Stage One vector is 0.

Stage One calibration:

- MD5: `9dd2efb9bc976c2095bd534d7b8d431c`
- Address at index 0: `19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN`
- Hal Finney's source post has paragraph initials `I F F W I W T A T S M A T I A T`.
- The sign initials are `I,T,A,S,M`; four exception paragraphs start `F,F,W,W`.
- For each of those four paragraphs, lowercase the first alphabetic character and uppercase the final alphabetic character. The changed edge letters spell `fS fT wN wM`; the uppercased final letters give `STNM`.
- All other source paragraphs remain unchanged.

This is the reliable transferable method. It does **not** by itself identify which paragraphs or sub-units are marked in Stage Two.

## Direct Stage Two clue chain in the chapter

The chapter's section "The Satoshi Code" builds a chain of instructions:

1. The text discusses the THOMAS / SATOSHI anagram and the letters I, T, A, S, M.
2. It quotes Hal's Bitcointalk passage containing: "Today, Satoshi's true identity ..." and ending "... I recognize the signs."
3. It says the phrase "recognize the signs" should be read as an instruction to decode the hidden meaning.
4. It explicitly says to look at the **last letter** of each of the four F/F/W/W paragraphs.
5. Those four endings are S, T, N, M; the text prints `STNM`, then `I STNM`, and connects it to the genesis-block signature `Nm ST`.
6. It says FF and WW have a dedication meaning; WW is `UUUU`, glossed as "four U, for you"; the reader is asked to identify FF.
7. It says the first four and last four words of the paragraph hinting at the solution matter. The strongest local reading is the quoted Hal paragraph: its first four words are `Today, Satoshi's true identity`; its last four are `I recognize the signs`. The chapter then reproduces these as separate quoted fragments, changing `true` to `real` in the first fragment. The following explanation combines the first words into "Today, I" and uses the remaining words to direct the reader to recognize the signs at paragraph ends.

This is a strong extraction clue, but it still leaves the exact Stage Two set of marked units unresolved.

## Independent structural audit of the current Wattpad text

Using `ci/base_chapter_lf.txt` on this branch:

- 273 paragraphs.
- Four deliberate F/F/W/W → S/T/N/M structures occur:
  - paragraphs 5–8
  - paragraphs 93–96
  - paragraphs 168–171
  - paragraphs 231–235, where paragraph 234 begins with I and is the intervening I-paragraph; the four F/F/W/W paragraphs are 231, 232, 233 and 235.
- In the first three groups, all four paragraphs are consecutive and their first/last letters are F/S, F/T, W/N, W/M.
- In the Finney quotation group, the intervening I paragraph ends in G and is not one of the four marked F/F/W/W paragraphs; the four relevant endings again give S/T/N/M.
- The repeated first/last four-word samples from the first three groups are not identical. They are contextual text, not a simple repeated literal payload.

Selected first-four / last-four word pairs:

| Paragraph | First four words | Last four words |
|---:|---|---|
| 5 | First thing I check | to use my keys |
| 6 | For those who don't | I created from that |
| 7 | When I wake up | to be alive again |
| 8 | When I died, they | course I believed them |
| 93 | For starters, define the | define the project's purposes |
| 94 | Fairly simple. This is | for the carbon budget |
| 95 | When defining this purpose | grycoins to CO2 emission |
| 96 | When setting those parity | approximately correct between them |
| 168 | For those who don't | elegant solution for this |
| 169 | Face it, I am | makes sense to object |
| 170 | While it may be | the case of Dorian |
| 171 | While it may be | protected, you need them |

The first three groups are in the opening "1." subsections of the three main parts. The fourth group is the embedded Finney quotation. This repetition is deliberate-looking and is more specific than selecting every paragraph whose initial is outside an anagram-derived alphabet.

## A tempting but unproven extension: THOASIM

The union of letters in THOMAS and SATOSHI is `THOASIM`. In the current 273-paragraph chapter, 93 paragraphs begin with a letter outside that set. A literal rule "flip every paragraph whose initial is not in THOASIM" is a possible extrapolation from Stage One, but it is not established by the clue text and has been reported as a negative in community sweeps. Do not treat the 93-paragraph count as the answer or launch another broad sweep on that assumption alone.

Likewise, the four repeated F/F/W/W groups and their subsets have already been tested in community research against several serialization recipes and indices, with no hit. These negative results apply only to the tested current-text candidates; they do not prove the 2019 source buffer was identical.

## Source-byte caveat — critical

Wattpad's `data-p-id` values verify the currently served paragraph text (272 of 273 direct paragraph MD5 matches; the duplicate paragraph's alternate ID is explained by Wattpad's duplicate-ID salt). That proves the present page has internally consistent stored paragraph content. It does **not** prove the current text equals the exact editor buffer Aoi hashed in July 2019.

Aoi explicitly said that edits to her Wattpad stories can cause their MD5 values to differ from the original puzzle text. The metadata for part 720888559 says it was last modified 2019-07-23, but metadata alone cannot prove what was in the author’s local hashing buffer on 2019-07-30. The public research maintainer reports that the original July 2019 draft has not been recovered from available archives. The April 2019 browser save mentioned in the Reddit discussion would be useful evidence, but it predates the July edit and is not automatically the final source.

Also, the July 30 re-funding changed the paragraph join to CRLFCRLF. The July 28 one-line-break instruction was superseded. Aoi confirmed "hit enter twice" as ASCII 13 10 13 10 on August 1. The 2019 Block 2 example later hashed with LF-LF despite Aoi's verbal CRLF explanation, so author descriptions of line endings should be checked against known digest vectors rather than assumed to define the byte buffer.

## What is now ruled out or deprioritized

- Do not run the May 2019 first-run eight-item / old Block-44 WIF construction as if it were the July RBB format.
- Do not append TOMI or a previous-block WIF to the July RBB candidate by default; the July 22 announcement contains no such field.
- Do not equate the 272/273 paragraph-ID check with historical byte identity.
- Do not expand the 93-paragraph THOASIM complement sweep without a more specific reason.
- Do not rerun the already-tested four-group subset family without changing the underlying source or extraction hypothesis.

## Next investigation order

1. Seek the exact July 23–30 source version, prioritizing any copy held by the April 2019 browser-save author and any local copy, export, screenshot or editor buffer from the July update. Compare text at paragraph and character level; metadata alone is insufficient.
2. Reconstruct the marked-unit rule from the chapter's own "first four / last four words", FF/WW dedication, and STNM end-letter instructions. Record each proposed unit and its clue before any hash test.
3. Distinguish paragraph ends, single line breaks inside paragraphs, sentence ends and final alphabetic characters. The 2019 worked example uses `himselF` at a line/sentence boundary, so a paragraph-edge-only model is not a safe universal assumption.
4. Use the Stage One vector and the 2019 Block 2 published MD5 prefix as preflight tests for any generalized parser. Do not accept a candidate merely because it matches a short MD5 prefix.
5. Only then run a small deterministic candidate family through the certified MD5 → BIP39 → BIP44 pipeline. A solution requires the exact live address match and independent reproduction.

## Evidence ledger

- Author's public-account audit: https://github.com/benevolentcyka/puzzle/blob/main/AUTHOR_AUDIT.md
- Current Wattpad API text: https://github.com/benevolentcyka/puzzle/blob/main/wattpad-api-720888559.txt
- Public discussion / correction thread: https://github.com/floflo777/open-crypto-puzzles/issues/39
- Original first-run Block 77 eight-item format (distinct puzzle): https://www.reddit.com/r/bitcoinpuzzles/comments/bkeggn/77_mbtc_quizchain_block_77/
- July 2019 RBB discussion archive: https://www.reddit.com/r/Grycoin/comments/chn8un/real_big_block_discussion/

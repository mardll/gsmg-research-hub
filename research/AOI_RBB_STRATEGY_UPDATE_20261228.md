# Aoi RBB — strategic decision update
Date: 2026-12-28
Branch: aoi-rbb-strategy-shift-20261228

## Decision
Do not launch another broad capitalization sweep. Prioritize the rule-generating selector and the human solver who actually recovered the demonstration method.

## Evidence that changes priority

### 1. The chapter body is probably not a lost, different draft
The Wattpad part was last modified at 2019-07-23T23:12:04Z; current RBB escrow was funded 2019-07-30. The current 273 paragraph IDs match stored paragraph-body MD5s for 272/273 paragraphs; the remaining duplicate "What?" ID is explained by a duplicate-ID salt. The current stored paragraphs joined with LF-LF are 45,450 bytes; one terminal LF gives API length 45,451. A browser copy-paste representation is 45,433 bytes after 17 trailing spaces are dropped, while six NBSPs remain. Public research reports no surviving 2019 capture of the chapter. This narrows the source issue: the stored body likely matches what existed at funding; the exact bytes read by Aoi's hash tool are still uncertain.

The public dossier already reports negative tests over 12,848 unique Wattpad reader-copy serializations; 3,030 Common-Crawl/userstyle/editor representations; 1,469,908 contiguous paragraph spans; 221,520 bounded two-edit variants; and other case-selection/paragraph-family sweeps. Do not repeat those exact families.

### 2. The missing format rule is likely recoverable from the Block 2 winner
The archived August 3, 2019 Grycoin Block 2 thread says the worked example is the method for both stages of Block 77. u/puzzleponky first asked for the unchanged input hash because their non-Windows copy had LF line breaks; Aoi supplied 7759227. The same user then claimed Block 2 and Stage One. Aoi congratulated them and stated they alone knew the complete "tricky bits"; the solver never posted the full solution. This person is the strongest human lead for the hidden selector, not merely a general community participant.

### 3. The case-flip unit is not always a paragraph edge
Three verified examples:
- Stage One uses F/F/W/W paragraphs: lowercase first alphabetic character, uppercase paragraph-final character.
- Block 2 illustrates I -> i at paragraph start and himself -> himselF at a sentence end inside that paragraph.
- Block 29 publishes voice -> vOIce in the second sentence, changing two internal letters, and calls it the same method as Block 2.

Therefore the remaining method is a clue-based selector with sentence/word-position logic; not a universal paragraph-edge toggle.

### 4. Reverse Turing outcomes are not enough by themselves
The initials of paragraphs 73-79 spell THISTWO. The two stated adoption outcomes are paragraph 81 (voluntary) and paragraph 83 (forced). A direct Stage-One edge-transform probe of those two paragraphs returned no hit at either LF-LF or CRLF-CRLF, with index 0; independent OpenSSL-based derivation verified both. This rejects only that simple selector/transform pairing.

## Next experiment
Build a selector-grammar comparison table with four columns per example:
1. source unit (paragraph, sentence, word);
2. clue that selects that unit;
3. positions whose case changes;
4. exact resulting letter pattern.

Use Stage One, Block 2, Block 29, and the RBB Satoshi Code passage. Do not hash new RBB candidates until the grammar predicts a unique, reviewable selection. Keep u/puzzleponky as the primary human lead; no outreach has been made on the user's behalf.

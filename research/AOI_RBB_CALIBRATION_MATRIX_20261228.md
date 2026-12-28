# Aoi RBB — cross-block marking calibration matrix
Date: 2026-12-28
Branch: aoi-rbb-strategy-shift-20261228

## Purpose
Separate three questions that earlier searches have sometimes collapsed:
1. Which text unit is selected (paragraph, sentence, word)?
2. Which letter positions are changed?
3. How are the resulting bytes serialized and passed into MD5?

A rule that describes one column does not automatically settle the other two.

## Known examples

| Example | Source unit | Selector evidence | Changed positions | What is actually known |
|---|---|---|---|---|
| Real Big Block Stage One | paragraph | Four exception paragraphs beginning F/F/W/W in Hal Finney's 16-paragraph post; recognized initials I/T/A/S/M are the keep class | first alphabetic character lowercased; paragraph-final alphabetic character uppercased | Exact input MD5 9dd2efb9bc976c2095bd534d7b8d431c; exact index-0 address 19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN |
| Grycoin Block 2 illustration | paragraph plus sentence | Aoi points to paragraph 5 because its first character is I; this is only an illustrative selected paragraph, not the complete published solution | paragraph initial I -> i; first sentence's final f in "himself." -> F | Base text MD5 7759227d7406d8230d7e3a8f7b9846d7; marked-answer prefix 3c6; the full selected set and solution remain unpublished |
| Quizchain Block 29 | word inside a sentence | The author explicitly identifies "voice" in the second sentence | interior letters o and i -> O and I, yielding vOIce | Published answer changes exactly two letters and says this uses the same method as Block 2 |
| RBB current chapter | paragraph / sentence / word still unresolved | Chapter's Satoshi Code explains first-letter signs and paragraph endings; three authored FFWW/STNM groups are repeated; Reverse Turing section contains THISTWO and two adoption outcomes | Not yet uniquely derived | Direct simple selectors tested so far are negative |

## Structural selector candidate: the three unbroken FFWW groups

The current normalized chapter contains exactly three authored contiguous FFWW quartets with paragraph-final letters STNM:
- ¶5–8 under "1. Second Coming"
- ¶93–96 under "1. Purpose of Grycoin"
- ¶168–171 under "1. My Identity"

The quoted Hal Finney passage has FFWIW rather than contiguous FFWW because an I-initial paragraph interrupts the sequence at ¶234. Removing that I paragraph leaves the four F/F/W/W source paragraphs ending STNM.

This gives a simple, deterministic selector candidate:
"Select every maximal contiguous FFWW quartet with STNM paragraph endings, excluding quoted passages that are interrupted by I."

It explains why the three authored groups form a repeated signature and distinguishes them from the embedded quotation. However, its resulting paragraph set is the same three hand-identified groups that prior community experiments have already tested under several case-flip modes. The selector itself is an important explanatory rule, but it does not yet supply a new letter-position operation or candidate bytes.

## RBB-native Reverse Turing observations

Paragraph initials ¶73–79 spell THISTWO. The two explicit outcome statements are:
- ¶81: humanity passes and adopts the fix voluntarily.
- ¶83: humanity fails and Aoi imposes adoption.

A Stage-One first/last paragraph-edge transformation of only ¶81 and ¶83 was independently tested under LF-LF and CRLF-CRLF, index 0; neither reached either escrow. This eliminates only that direct operational interpretation.

## The key distinction to preserve

The three known examples already demonstrate at least three position types:
- paragraph initial and paragraph final;
- paragraph initial and sentence final;
- interior letters within a word in a particular sentence.

Therefore, treating the whole system as a universal "flip first and last letter of selected paragraphs" rule is unjustified. Conversely, testing all arbitrary case toggles ignores the strong natural-language selector evidence. The work should identify a source-grounded selector first, then determine whether that selector points to paragraph, sentence, or word positions.

## Next decision

The highest-value missing information is still the full Block 2 rule. The archived winner u/puzzleponky claimed both Block 2 and Stage One and Aoi said they alone knew the "tricky bits". Public records do not contain the solution. A targeted human request for the selection and position rule is more likely to close the gap than another broad RBB sweep.

No outreach has been made on the user's behalf.

## First-occurrence identity rule — newly verified

The first-run examples show a second operation beyond the Stage-One paragraph-edge rule:

- Block 2: in the question sentence, uppercasing the first occurrence of each character in YANG produces selected letters AGYN in text order. The A in "A similar" is already uppercase; the first G, Y, and N are in "message", "you", and "on".
- Block 29: the clue selects sentence 2, "A pleasant female voice." Uppercase the first occurrence of each letter in AOI: the A is already uppercase and the O/I in "voice" become vOIce.

This is strong support for a clue-selected scope plus first-occurrence-per-target-character operation. It does not tell us which scope applies in RBB.

A multiplicity-corrected RBB probe used HALFINNEY, THOMAS, SATOSHI, and HAROLDTHOMASFINNEY, across:
- whole chapter (¶1–273);
- Satoshi Code section (¶175–246);
- each authored FFWW quartet (¶5–8, ¶93–96, ¶168–171).

Each was tested with first-occurrence uppercasing alone and combined with the three authored FFWW/STNM edge flips, two joins, indices 0–5. Result: 40 selector hypotheses, 480 new derivations, no hits. The independent verifier checked 492 total derivations including the earlier Reverse-Turing probe, with zero mismatches and zero target hits. See E-RBB-015 in research/experiments.jsonl.

## Sentence-scope probe — E-RBB-017

The calibrated Block 2/29 operation was applied independently within the first sentence and last sentence of each clue-selected paragraph, with multiplicity preserved. Scope sets were: all chapter, Satoshi Code, non-THOASIM initials, three authored FFWW quartets, and the four F/F/W/W Finney quote paragraphs. Four identities and two mutation modes produced 80 hypotheses and 960 derivations across CRLFCRLF/LF-LF and indices 0-5. The independent oracle rechecked 1,932 total candidates across the accumulated result files with zero mismatches and zero target hits.

This closes only first/last sentence scopes under the stated names and paragraph selectors. The next narrow unit suggested by “at the end of the relevant paragraphs” is the last word/final four words of clue-selected paragraphs; do not expand to arbitrary internal sentence spans.

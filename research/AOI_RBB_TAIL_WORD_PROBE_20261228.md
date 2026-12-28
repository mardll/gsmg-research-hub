# Aoi RBB — final-word scope probe results
Date: 2026-12-28
Branch: aoi-rbb-strategy-shift-20261228

## E-RBB-018: last word and last four words

Run: https://github.com/mardll/gsmg-research-hub/actions/runs/52205298277

The RBB explanation calls for signs at the ends of relevant paragraphs and separately refers to the last four words of the hinting paragraph. Therefore each selected paragraph's last word and last four words were treated as independent scopes. The calibrated Block 2/29 first-occurrence rule was applied to each window.

Six paragraph selector sets:
- whole chapter (273)
- Satoshi Code (72)
- paragraph initials outside THOASIM (93)
- F/W-initial paragraphs (41)
- the three authored FFWW quartets (12)
- the four F/F/W/W paragraphs in the embedded Finney quotation (4)

Four target identity strings, preserving repeated-letter multiplicity:
- HALFINNEY
- THOMAS
- SATOSHI
- HAROLDTHOMASFINNEY

For each selector, two windows and two mutation modes were tested:
- last word / last four words;
- first-occurrence uppercasing only / same plus Stage-One paragraph-edge flips.

Both CRLFCRLF and LF-LF joins, BIP44 indices 0-5, both RBB escrow targets.

Coverage: 96 hypotheses, 1,152 new derivations. The Stage-One vector, Block 2 tail-window partial marking, Block 29 AOI and both base digest gates passed.

## Independent result
The current accumulated verifier rechecked all result files:
- 3,144 total candidate addresses;
- 0 address mismatches;
- 0 live or old escrow hits.

No RBB solution found. This closes only the declared final-word/final-four-word selectors and transformations.

## Decision
Do not continue expanding the same first-occurrence identity model into arbitrary subwindows. The remaining route should be either (1) a genuinely different clue-derived positional rule, or (2) primary-source verification of whether the July 30 removed twist changed the old escrow's text composition / format. Any new cryptographic experiment must have an exact predicted selector before hashing.

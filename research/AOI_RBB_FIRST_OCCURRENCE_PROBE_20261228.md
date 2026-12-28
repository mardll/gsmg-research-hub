# Aoi RBB — first-occurrence identity probe
Date: 2026-12-28
Branch: aoi-rbb-strategy-shift-20261228

## Confirmed operation from two first-run examples

### Block 2 — surname YANG
The solution sentence was:
"I posted A similar message to the Basecamp, but had to also come visit you all here on Reddit."

Aoi's published solution uppercases the first occurrence of each character in the clue-derived surname YANG:
- A: already uppercase in "A similar";
- G: first occurrence in "messaGe";
- Y: first occurrence in "You";
- N: first occurrence in "oN".

The selected uppercase letters in text order are AGYN, an anagram of YANG. This matches the published solution exactly.

### Block 29 — identity AOI
The clue selects the second sentence: "A pleasant female voice."
Uppercase the first occurrence of each character in AOI:
- A: already uppercase as the sentence initial;
- O and I: first occurrences in "vOIce".

The resulting sentence "A pleasant female vOIce." matches the published solution exactly.

These examples establish a reusable rule: first occurrence of each character in a clue-derived target string is uppercased within a clue-selected text scope. The target string and scope come from separate clues; the rule does not imply that all text is always one scope.

## RBB test matrix

Target strings, taken from the Satoshi Code and the established Hal Finney identity:
- HALFINNEY (repeated N preserved);
- THOMAS;
- SATOSHI (repeated S preserved);
- HAROLDTHOMASFINNEY (full name, repeats preserved).

Scopes:
- whole chapter ¶1–273;
- Satoshi Code ¶175–246;
- first FFWW quartet ¶5–8;
- second FFWW quartet ¶93–96;
- third FFWW quartet ¶168–171.

For each scope and identity:
1. uppercase the first occurrence of each required character, preserving target multiplicities;
2. repeat with the three authored FFWW/STNM paragraph edge flips added.

Both paragraph joins (CRLFCRLF and LF-LF), external derivation indices 0–5, and both RBB escrow targets were checked.

## Results

- 40 selector hypotheses.
- 480 new candidate derivations.
- All known-example and Stage-One preflight checks passed.
- A second BIP39/BIP32/P2PKH implementation recomputed 492 total candidates (including the 12 previous Reverse-Turing candidates).
- Address mismatches: 0.
- Live or old escrow hits: 0.

GitHub Actions run: https://github.com/mardll/gsmg-research-hub/actions/runs/52203412678

## Strategic interpretation

The first-occurrence rule is now established for Block 2 and Block 29 but direct transfer to the RBB identities/scopes above is negative. The most important unknown is the scope selector: Block 2 selects a whole question sentence, Block 29 selects sentence 2, while the RBB explanation says to inspect the ends of "relevant paragraphs". The next search should identify the exact relevant paragraph/sentence scopes before doing any more capitalization or wallet work.

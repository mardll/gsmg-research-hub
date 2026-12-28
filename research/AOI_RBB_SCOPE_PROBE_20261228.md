# Aoi RBB — per-paragraph and sentence-scope probe results
Date: 2026-12-28
Branch: aoi-rbb-strategy-shift-20261228

## Why these scopes were tested
Block 2 and Block 29 establish a rule: in a clue-selected text scope, uppercase the first occurrence of each character in a clue-derived identity, preserving repeated letters. The RBB clue says to recognize signs at the ends of relevant paragraphs. The tests therefore separated paragraph, first-sentence and last-sentence scopes rather than assuming one whole-text scope.

## E-RBB-016: per-paragraph scope
Run: https://github.com/mardll/gsmg-research-hub/actions/runs/52204118598

Five paragraph selector sets:
- all chapter: 273
- Satoshi Code: 72
- non-THOASIM initials: 93
- F/W-initial: 41
- three authored FFWW quartets: 12

Four target strings:
- HALFINNEY
- THOMAS
- SATOSHI
- HAROLDTHOMASFINNEY

Two modes:
- uppercase first occurrence of each target character within every selected paragraph;
- same plus Stage-One first/last paragraph-edge flips.

Both paragraph joins and indices 0-5 were tested. Result: 40 selector/mode hypotheses, 480 derivations, no hit.

## E-RBB-017: first/last sentence scopes
Run: https://github.com/mardll/gsmg-research-hub/actions/runs/52204697891

Five paragraph selector sets:
- all chapter: 273
- Satoshi Code: 72
- non-THOASIM initials: 93
- three authored FFWW quartets: 12
- embedded Finney F/F/W/W paragraphs: 4

For each selected paragraph, first sentence and last sentence were tested as separate scopes. The same four identities and two transform modes were used. Both joins and indices 0-5.

Result: 80 hypotheses, 960 derivations.

## Independent verification
The final workflow used:
- pinned, vendored oracle files (Git blob IDs checked before execution);
- dependency-free BIP39/BIP32/secp256k1 first oracle;
- independent cryptography/OpenSSL secp256k1 second oracle;
- Block2/YANG calibration;
- Block29/AOI calibration;
- Stage-One address vector;
- both base MD5 gates.

Across all accumulated Reverse-Turing, aggregate first-occurrence, per-paragraph and per-sentence result files:
- 1,932 candidate addresses independently recomputed;
- 0 address mismatches;
- 0 target hits.

The two current RBB escrow addresses remain unmatched. These experiments falsify only their stated selector/scope/identity/transform/serialization/index combinations.

## Strategic decision
Do not repeat the tested scopes. The exact phrase “at the end of the relevant paragraphs” makes a last-word or final-four-word scope more defensible than arbitrary interior sentence boundaries. Next step is a deterministic census of paragraph-final words and first-occurrence positions in the Satoshi Code and the three authored FFWW quartets, then a narrowly declared probe only if one selector is justified by text.

## Final-word / final-four-word scope — E-RBB-018

Because the RBB text says "at the end of the relevant paragraphs" and explicitly references the last four words of a hinting paragraph, a bounded probe treated each paragraph's final word and final four words as separate scopes. It tested six clue-derived paragraph sets, four identity strings, first-occurrence-only and first-occurrence-plus-Stage-One-edge modes, both joins and indices 0-5. The workflow completed successfully: 96 hypotheses, 1,152 derivations. Independent verification of all accumulated result files covered 3,144 addresses, zero mismatches, zero target hits. Run: https://github.com/mardll/gsmg-research-hub/actions/runs/52205298277.

The final-word / final-four-word interpretation is negative only for the declared names and sets. The remaining gap is a clue-derived selector that chooses some smaller unit or a different operation; do not repeat these exact windows.

# Aoi RBB — Learning ledger
Updated: 2026-12-28
Branch: aoi-rbb-strategy-shift-20261228

## Objective
Find an independently reproducible exact input for RBB target 14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W. A candidate is not solved until exact bytes -> MD5 -> BIP39 -> BIP44 reproduces the target and an independent verifier reproduces it.

## What is now established

### K3 edge-only sweep is a valid bounded negative
Run #76 / GitHub Actions run 50573237383 in gucci-strollers-2024-baller-4life/grycoin-archive checked out commit 8ee5b69c1297739a9b1c51cb9ee2021e02f6bb3b on 2026-12-20.
- k3.py SHA: af34e2cd731a13171111ab763af9371490fad0e2.
- rtl_ci.py SHA: 724642712ecd8f0c207fc492d28847c51c777147.
- Each candidate starts from a fresh paragraph list and toggles exactly three of 544 first/last alphabetic positions. It does not use an in-place mutate-and-restore loop.
- The code prechecks LF-LF and CRLF-CRLF base MD5s and the workflow also checks Stage One and Block 76 derivation vectors.
- 20/20 jobs completed successfully. Every one produced DONE for both joins; all 40 logs were checked for HIT lines and none were present.
- Per join: C(544,3)=26,683,744. Total across two joins: 53,367,488 derivations, index 0, both live and old escrow addresses.
- The rank/unrank logic was independently checked against itertools.combinations for N=3..10. The 20 shard intervals partition [0,26,683,744) exactly.

This run is distinct from older K3/structured sweeps that another researcher later invalidated for a restore bug. Do not generalize the bug notice to this run: this run's checked-out source and fresh-copy candidate construction show no restore operation to corrupt. Retain it as a bounded negative.

## What is not established
- This does not close arbitrary interior-letter flips, K=4+, sentence/word-internal selections, other historical byte bodies, other derivation indices, or extra input fields.
- Current Wattpad p-id checks verify current paragraph bodies, not the exact historical editor buffer in July 2019.
- Block 2's double pipeline is a documented mechanic for that other puzzle; do not port it to RBB without a direct bridge.
- The eight-item / Block44 WIF structure remains quarantined as cross-puzzle contamination unless a primary RBB clue ties it to this final stage.
- Reported negative families from third-party retraces remain secondary evidence unless their code, parameters, bytes, and full completion are audited.

## Strategy decision
Stop repeating paragraph-edge K3 work. The next high-value work is evidence-led:
1. Recover or narrow the July 23-30 2019 source revision / editor serialization. Seek the April capture as an earlier baseline and specifically any July export, browser cache, screenshot, or participant copy.
2. Formalize the exact clue grammar in paragraphs around the Satoshi Code and reverse-Turing sections. Extract only deterministic, clue-licensed selectors; do not enumerate arbitrary names or wordlists.
3. Keep input-composition hypotheses separate: bare chapter, chapter plus the Stage-One WIF, optional TOMI metadata, and the Round-2 Block-2 double pipeline are different mechanisms. Only test a composition after finding an RBB-specific textual instruction.
4. Require each experiment to declare source bytes, transforms, serialization, derivation index, target(s), exact coverage, and a falsifier before running.

## Next experiment selected: E-RBB-005 — clue grammar / boundary selector derivation
Produce a small table for every paragraph in the Satoshi Code section and the reverse-Turing sections:
- section heading and paragraph number;
- first four / last four words;
- first and final alphabetic character;
- sentence-internal boundaries;
- exact quoted or reprinted-source status;
- any author instruction explicitly defining an operation.

Then derive the smallest selector rule that explains the Stage One example and the Block 2 sentence-internal illustration without silently treating them as one boundary type. Before an RBB hash run, apply that rule to the chapter and publish the selected positions as a reviewable deterministic set. Run only if the selector is low-complexity and independently justified by text evidence.

## Status
No RBB solution found. No new RBB hash sweep was launched in this turn.
 
## Additional clue-grammar result (E-RBB-005)
The Satoshi Code instructions in paragraphs 228-246 explicitly explain the Stage One extraction: paragraph initials ITASM are the recognized signs; four FFWW exceptions are selected; their final letters yield STNM; the continuation names the relevant paragraph ends. The chapter repeats FFWW/STNM in three authored groups (¶5-8, ¶93-96, ¶168-171), so this motif is not a unique Stage Two selector. The three groups' first/last four words differ; no one group is selected without an additional textual rule. See AOI_RBB_E005_CLUE_GRAMMAR_20261228.md.

## Additional audit result (E-RBB-006)
The independent K3 combination rank audit was executed with Python 3 and passed for N=3..10 against itertools.combinations. C(544,3)=26,683,744 and the 20 intervals are disjoint and exhaustive. This independently validates the combination-index partition mathematics; the full cryptographic sweep result is separately supported by the 20 completed workflow logs.

## Corrected next decision: E-RBB-007
Do not run another capitalization brute-force sweep yet. Investigate the historical 2019 input and derive a selector from direct chapter instructions. Keep three questions separate:
1. Which paragraphs/words are selected as signs?
2. Which case positions are changed (paragraph start, paragraph end, sentence end, or interior word)?
3. What exact byte string is fed into MD5, including the July 30 removed twist and any still-required format field?

For the next test, create a complete feature census for paragraphs 175-246: section, exact paragraph text/hash, first/last four words, initial/final alphabetic positions, sentence boundaries, quote/reprint flag, and whether the paragraph itself contains an explicit extraction instruction. Use it to compare hypotheses; do not run a wallet derivation until one model predicts a unique, reviewable set.
 
## New RBB-native structural lead (E-RBB-007)
Paragraph initials 73-87 in the Reverse Turing Test section are exactly THISTWOIVWTSITB. The first seven form THIS (¶73-76) + TWO (¶77-79); the next eight form two consecutive four-paragraph groups: IVWT (¶80-83) and SITB (¶84-87). THISTWO appears once in the full 273-paragraph initial sequence (using a placeholder for the one non-alphabetic paragraph). This is a strong structural observation, but its cryptanalytic meaning is open. The eight paragraphs are not yet proven to be ciphertext/plaintext items, and this must not be conflated with the separate May first-run Block77/Block44 WIF mechanism. The 89-row feature census is stored in AOI_RBB_CLUE_CENSUS_20261228.jsonl; its sentence-boundary feature is heuristic and must be checked against raw punctuation before it is used as a selector.

## Updated next experiment: E-RBB-008 — test the two groups, not a brute-force expansion
1. Compare the semantics, sentence boundaries, first/last four words, and paragraph tails of ¶80-83 against ¶84-87.
2. Determine whether “two ways to make sure of adoption” in ¶77 maps exactly to those two four-paragraph groups.
3. Test only interpretations that make predictions about the contents/order of both groups (e.g., one is the test path and the other the fallback path); reject any model that only explains one group.
4. Do not append Block44 WIF, a TOMI word, or a double-pipeline step unless this RBB section provides a direct bridge.
5. Only after a deterministic rule is selected, derive a tiny candidate set and compare exact full-pipeline target outputs.
 
## E-RBB-008 — bounded Reverse-Turing candidate matrix (2026-12-28)
Two GitHub Actions runs succeeded:
- Primary computation: https://github.com/mardll/gsmg-research-hub/actions/runs/52200282840
- Independent address recomputation: https://github.com/mardll/gsmg-research-hub/actions/runs/52200440748

Preflight:
- Base chapter has 273 paragraphs and 45,450 characters when serialized with LF-LF paragraph separators.
- Exact base MD5 gates passed: LF-LF 46a308c279540a33e977ea1f660e8458; CRLF-CRLF bd07e6ee209c5ab65d874bbbcfccda18.
- Stage One MD5 9dd2efb9bc976c2095bd534d7b8d431c -> 19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN passed.

Five explicit selectors were tested using the Stage-One edge operation (lowercase first alphabetic char, uppercase last alphabetic char) for CRLF-CRLF and LF-LF, BIP44 index 0:
1. H1, non-ITASM within ¶80-87: paragraphs 81,82,87; initials VWB.
2. H2, all ¶80-87: initials IVWTSITB.
3. H3, non-ITASM within ¶73-87: paragraphs 74,78,79,81,82,87; initials HWOVWB.
4. H4, first 4 only: ¶80-83; initials IVWT.
5. H5, second 4 only: ¶84-87; initials SITB.

Result: 10/10 derivations completed; no address matched either live RBB target 14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W or old escrow 1EFojcAo2vbhRGCGCa7q8Wwvzss28mhQYC.

Independent verification:
- Primary oracle is the dependency-free btc.py from immutable source commit 8ee5b69c1297739a9b1c51cb9ee2021e02f6bb3b.
- A second implementation uses cryptography/OpenSSL secp256k1 plus separate BIP39 entropy/mnemonic, PBKDF2-HMAC-SHA512, BIP32 child derivation, compressed public keys, HASH160, and Base58Check.
- Stage-One vector passed under both.
- All 10 candidate addresses were independently recomputed: 0 mismatches, 0 target hits.

Interpretation:
This closes only five simple Stage-One edge-flip selector transfers, two paragraph serializations, index 0, current chapter bytes. It does not falsify the THISTWO structural clue itself; it falsifies these five attempted operational readings. It does not cover alternate historical July 2019 bytes, other selectors, sentence-internal or interior-letter operations, or nonzero derivation indices.

Next decision:
Do not widen this to a blind selector/wordlist sweep. Investigate the actual meaning of the “two ways” sentence and whether the two 4-paragraph groups encode separate operations or two parts of one construction. Derive any next candidate only if both groups jointly predict a deterministic transform. In parallel, pursue recovery of the July 23-30 2019 source revision.

## E-RBB-009 — exact permutation-null audit of THISTWO
The complete 273-initial sequence contains THISTWO exactly once, at paragraphs 73-79. A Python audit ran in GitHub Actions run 52200901258 and passed. Under the null model that uniformly permutes the existing 273 initials while preserving their exact letter counts, the expected number of occurrences of this specified 7-symbol pattern is exactly 1719025/69082591552 (≈0.0000248836). By Markov's inequality this is also an upper bound on the chance of at least one occurrence under that null. This is only a structural diagnostic: it does not preserve section/semantic correlations and has no correction for post-hoc searching across many patterns.
The local context is stronger than the statistic alone: paragraph 77 explicitly says “There are two ways to make sure of adoption.” The exact structural observation is therefore worth retaining as likely signposting, but it is not an extraction algorithm.

## E-RBB-010 — what the “two ways” actually are
The two outcomes are explicitly:
- ¶81: humanity passes the reverse Turing test and voluntarily adopts the fix;
- ¶83: humanity fails, so Aoi imposes adoption (with a “startover” option).
These two outcomes occur inside the first four-paragraph unit ¶80-83. The second unit ¶84-87 explains why humanity receives a last chance and then shifts to the publication click. Thus the story does not support a simple one-unit-per-outcome mapping. The next investigation should focus on whether the two outcome statements or their sentence boundaries mark selected text, not on treating both 4-paragraph groups as two ciphertext/plaintext sets.

## Calibration correction
The heading “3. Reverse Turing Test” is also the exact verified solution string for sibling Quizchain2 Block 75 in floflo777/open-crypto-puzzles/analysis/calibration.md (commit blob 82f36425fd897027b3ff7db2172d07ea1fa896ee). The section title can be a reused solved-block answer. Do not use it as independent evidence of an RBB cipher. The THISTWO initials pattern and the nearby sentence remain the stronger RBB-native observations.
 
## E-RBB-011 — direct two-outcome selector probe
The semantic reading of "two ways to make sure of adoption" maps to paragraph 81 (voluntary adoption) and paragraph 83 (forced adoption). A direct probe selected those two paragraphs and applied the Stage-One operation (first alpha lower, last alpha upper), under CRLFCRLF and LF-LF at index 0. Run https://github.com/mardll/gsmg-research-hub/actions/runs/52202334741 completed successfully; both source-base MD5 gates and the Stage-One calibration passed. Results:
- CRLFCRLF: MD5 267a99810e8f4bddf0eafe5c2780fee8 -> 13jHbijq6TYmpevV1hsqpcmqzoseppMwER.
- LF-LF: MD5 dcffc2fb213e86ba18d4f6decbf63998 -> 16rwGiEPW93e3zWwowDiz5kyFqjFP5BnGL.
- Independent BIP39/BIP32/OpenSSL verifier recomputed both addresses, 0 mismatches; neither target matched.
This closes only the direct two-paragraph / Stage-One-edge-rule reading, not the semantic clue or other sentence-based operations.

## Source-provenance correction (E-RBB-012)
The historical-byte question needs a narrower description. The Wattpad part was last modified at 2019-07-23T23:12:04Z, seven days before the current escrow funding. Current paragraph IDs validate 272/273 stored paragraph bodies; the single exception is a duplicate "What?" ID explained by Wattpad's duplicate-ID salt. The 273 stored paragraphs joined with LF-LF are 45,450 bytes; a terminal LF gives the API's reported length 45,451. A browser copy-paste reconstruction is 45,433 bytes after dropping 17 trailing spaces while retaining six NBSPs. The public research dossier reports no 2019 capture of the chapter in Wayback, archive.today, or Common Crawl after its stated searches. Therefore a wholly different July 30 chapter draft is not the leading hypothesis: the stored text body is likely the same as at funding. What remains open is the exact copied/rendered byte stream, whitespace handling and the still-unidentified transformation twist. The public dossier already reports targeted negative tests for 12,848 reader-copy serializations, 3,030 Common-Crawl/userstyle serializations, 1,469,908 contiguous spans and other families; do not repeat these.

## Highest-value next lead: the Block 2 / Stage One solver
The archived 2019 Block 2 and Stage One threads identify u/puzzleponky as the winner of both. Aoi explicitly congratulated them and said they alone knew the full "tricky bits"; they did not publish the solution. The solver's Block 2 question to Aoi also confirms they requested the base MD5 because their non-Windows copy produced LF line breaks, and Aoi supplied prefix 7759227. This makes the solver the best human source for the missing Block 2 marking rule and likely the fastest route to the RBB method. No outreach has been made on the user's behalf.

## Cross-block marking evidence
Three separate known examples now need to be modelled without forcing them into one paragraph-edge rule:
- Stage One: four F/F/W/W exception paragraphs; first alpha lower, paragraph-final alpha upper; exact escrow match.
- Grycoin Block 2: the author illustrates an I -> i at paragraph start and the first-sentence end "himself" -> "himselF"; full selection remains unpublished.
- Quizchain Block 29: exact published answer changes "voice" to "vOIce" in the second sentence, two interior letters, and calls it the same method as Block 2.
The method therefore includes clue-driven interior/sentence-position case changes, not just paragraph first/final letters.

## Strategic decision E-RBB-013
Stop generic RBB hash expansion. The next meaningful unit of work is to reconstruct the selector grammar from Stage One, Block 2, Block 29 and the RBB Satoshi Code passage. The best external evidence is still with u/puzzleponky. Within public evidence, inspect the exact "Satoshi Code" rule and the three unbroken authored FFWW groups versus the interrupted Finney quotation. Any new hash experiment must specify a selector and boundary type first; no more broad case-toggle sweeps.
 
## E-RBB-013 — repeated signature selector
The current text has three contiguous authored FFWW quartets with paragraph-final STNM at ¶5-8 (Second Coming), ¶93-96 (Purpose of Grycoin) and ¶168-171 (My Identity). The embedded Finney quote is FFWIW with an I paragraph interrupting the last two W paragraphs. A deterministic selector "all maximal contiguous FFWW quartets ending STNM" explains the repeated authored motifs and excludes the interrupted quotation. This is a structural selector candidate, not a new cryptographic candidate: those three groups and simple paragraph-edge transforms were already covered by prior experiments. See AOI_RBB_CALIBRATION_MATRIX_20261228.md.

## Corrected experiment priorities
The source-body history is now lower priority than the selection/position grammar. The most valuable missing information is the unpublished Block 2 method held by u/puzzleponky. The cross-block examples show paragraph-edge, sentence-edge and interior-word changes, so do not assume a universal first/last paragraph rule. The next local task is a selector-grammar table and its predictions, not another generic hash expansion.

## E-RBB-014 — first-occurrence identity rule confirmed on Block 2 and Block 29
Aoi's first-run Block 2 solution for family name YANG can be reconstructed by uppercasing the first occurrence of each letter in the question sentence: A is already uppercase in "A similar"; G is the first G in "message"; Y is the first Y in "you"; N is the first N in "on". The selected letters in text order are AGYN, an anagram of YANG.
Block 29 selects the second sentence, "A pleasant female voice." and the first occurrences of A/O/I produce "A pleasant female vOIce." This exactly matches the published answer. The examples establish the rule only when the text scope and identity string are supplied by the clue; they do not establish that a whole chapter is always one scope.

## E-RBB-015 — multiplicity-corrected RBB first-occurrence probe
The candidate script explicitly preserves repeated letters (HALFINNEY has two N; SATOSHI has two S). Four clue-derived identities were tested: HALFINNEY, THOMAS, SATOSHI and HAROLDTHOMASFINNEY. Five scopes were tested: the whole 273-paragraph chapter, the Satoshi Code section ¶175-246, and each FFWW quartet ¶5-8, ¶93-96, ¶168-171. For each scope and identity, candidates used first-occurrence uppercasing alone and that operation plus the three FFWW/STNM edge transforms. Both CRLFCRLF and LF-LF paragraph joins and external BIP44 indices 0-5 were tested.
- 40 selector hypotheses.
- 480 derivations in this family.
- Independent cryptographic verifier rechecked these plus the 12 earlier Reverse-Turing candidates: 492 total.
- Block 2 YANG and Block 29 AOI calibration fixtures pass.
- Stage One vector and both base digest gates pass.
- 0 address mismatches; 0 target hits.
Workflow: https://github.com/mardll/gsmg-research-hub/actions/runs/52203412678.

This rejects the direct first-occurrence identity transfer for the declared names/scopes. It does not reject per-paragraph or per-sentence subscopes selected by a separate textual clue, nor other target strings not named here. The preliminary run that deduplicated target letters is superseded; only the multiplicity-corrected run above is evidence.

## Current strategic decision
The case method is now better understood, but the crucial unresolved variable is the scope selector. Block 2 used one question sentence and Block 29 used sentence 2. RBB's own explanation says "the ends of the relevant paragraphs", suggesting multiple explicitly selected paragraph scopes. Next work should identify exactly which RBB paragraphs are "relevant" and whether each paragraph or sentence is a separate scope. Do not repeat whole-chapter, Satoshi-Code-section, or FFWW-quartet first-occurrence probes for the same four identities.

## E-RBB-016 — per-paragraph identity-scope probe
Run https://github.com/mardll/gsmg-research-hub/actions/runs/52204118598 completed successfully. It tested four identities (HALFINNEY, THOMAS, SATOSHI, HAROLDTHOMASFINNEY) independently within each paragraph in five selector sets: the whole chapter (273), Satoshi Code (72), non-THOASIM-initial paragraphs (93), F/W-initial paragraphs (41), and the three authored FFWW quartets (12). It tested first-occurrence uppercasing alone and combined with the Stage-One paragraph-edge operation, both CRLFCRLF/LF-LF joins and indices 0-5: 40 hypotheses, 480 derivations. Block 2/YANG, Block 29/AOI and Stage One calibrations passed. No address matched either escrow.

## E-RBB-017 — first/last sentence identity-scope probe
Run https://github.com/mardll/gsmg-research-hub/actions/runs/52204697891 completed successfully. It treated each selected paragraph's first sentence or last sentence as an independent scope, then applied the calibrated first-occurrence identity operation. Scopes: whole chapter (273 paragraphs), Satoshi Code (72), non-THOASIM paragraphs (93), three authored FFWW quartets (12), and the four F/F/W/W paragraphs in the embedded Finney quotation. Identities: HALFINNEY, THOMAS, SATOSHI and HAROLDTHOMASFINNEY. Modes: sentence first-occurrence only, and same plus Stage-One paragraph-edge flip. Both CRLFCRLF/LF-LF joins and BIP44 indices 0-5 were tested: 80 hypotheses and 960 derivations.

The independent verifier used a separate cryptography/OpenSSL secp256k1 implementation and rechecked 1,932 candidate addresses across the Reverse-Turing, aggregate first-occurrence, per-paragraph and per-sentence result files. It reproduced the Stage-One vector; Block2/YANG and Block29/AOI fixtures passed; base digests passed; address mismatches=0; target hits=0. This is a bounded negative, not proof that no possible selector or sentence operation exists.

## Current strategic boundary
The declared whole-chapter, Satoshi-Code, FFWW, non-THOASIM, per-paragraph, first-sentence and last-sentence first-occurrence families are now closed for the four stated identities and the two declared serialization joins at indices 0-5. Do not repeat these. Remaining plausible clue-led units are narrower: last four words / final word of relevant paragraphs; selected positions within the Satoshi quote; or other target string directly derived from the exact clue. Before another wallet test, write the exact selector and positions to a new experiment spec and preflight it on known examples.

## E-RBB-018 — six-index consolidated first-occurrence and Reverse-Turing matrix
Primary workflow: https://github.com/mardll/gsmg-research-hub/actions/runs/52204937801
Source commit: 5d3f32effb8539188cbf8b1a6819b36c8838bc75

A source-format audit caught that the initial Reverse-Turing-only probe had checked index 0, while the maintained RBB puzzle specification says to test BIP44 external indices 0 through 5. That narrow probe was expanded to all six indices; the same run also consolidates the clue-derived first-occurrence probes.

The workflow tested 332 candidate text serializations, each under LF-LF and/or CRLF-CRLF as declared by the family, and independently recomputed 1,992 BIP44 addresses:
- Reverse-Turing Stage-One edge-flip selectors: six selectors (including the two explicit adoption paragraphs ¶81/¶83), two joins, six indices = 72 address derivations.
- Whole-scope first-occurrence identity rule: 40 hypotheses = 480.
- Independent per-paragraph first-occurrence rule: 40 hypotheses = 480.
- First/last-sentence first-occurrence rule: 80 hypotheses = 960.

Identities: HALFINNEY, THOMAS, SATOSHI, HAROLDTHOMASFINNEY; duplicate-letter multiplicity is preserved. The known Block 2/YANG, Block 29/AOI, Stage One, and both source MD5 preflights passed. The main oracle and independent cryptography/OpenSSL oracle agreed on all 1,992 addresses: address_mismatches=0, target_hits=0.

This supersedes the earlier Reverse-Turing-only index-0 result for the six selectors included above. It does not close untested historical July 2019 source bytes, other target strings, interior-word scopes not described in these tests, non-contiguous selectors, or extra input fields. Do not repeat the four identities at the tested whole-chapter, Satoshi Code, FFWW, non-THOASIM, paragraph, first-sentence or last-sentence scopes.

## Strategic decision E-RBB-019
The next best experiment is no longer another simple capitalization interpretation. The remaining textual clue says to identify the “relevant paragraphs” and read their ends. The next analysis should inspect paragraph-ending *words* and last-four-word units in the Satoshi Code region, while preserving the direct source instruction and separating:
1. which paragraphs are selected;
2. which ending unit is read (last alphabetic character, last word, last four words, final sentence);
3. whether the output is a case transform or a candidate solution string.
Only a small candidate set should proceed to the wallet oracle after it has been explicitly predicted.

## E-RBB-018 — final-word / final-four-word probe
Run https://github.com/mardll/gsmg-research-hub/actions/runs/52205298277 completed successfully using pinned, vendored oracle files and an independent OpenSSL verifier. It treated each selected paragraph's final word or final four words as an independent scope, then uppercased first occurrences of each target identity character, preserving multiplicity.
Scopes: whole chapter (273), Satoshi Code (72), non-THOASIM initials (93), F/W initials (41), three authored FFWW quartets (12), embedded Finney F/F/W/W paragraphs (4). Identities: HALFINNEY, THOMAS, SATOSHI, HAROLDTHOMASFINNEY. Two modes: tail-window first-occurrence only and same plus Stage-One first/last paragraph-edge flips. Both joins and indices 0-5.
Coverage: 96 hypotheses, 1,152 new derivations. The final independent verifier rechecked all result files, 3,144 addresses total: 0 mismatches, 0 target hits. Block2 tail-window partial-marking, Block29 exact AOI, Stage One vector and base MD5 gates passed.
This rejects only these explicit final-word/final-four-word scopes and target strings; it does not test every internal position in a final sentence or a selector not listed above.


## Current status after E-RBB-018
The following calibrated first-occurrence scopes are now closed for the declared identity strings and selectors:
- aggregate whole-scope (whole chapter, Satoshi Code, FFWW quartets);
- independent per-paragraph;
- first sentence and last sentence per selected paragraph;
- final word and final four words per selected paragraph.
The entire accumulated result set was independently checked: 3,144 address derivations, 0 mismatches, 0 target hits.
Do not expand into generic case-flip enumeration. The next productive work must derive a different positional selector from the clue text itself, or establish the removed-twist/old-escrow input composition from primary transaction evidence.

## E-RBB-018 — final-word / final-four-word probe
Run https://github.com/mardll/gsmg-research-hub/actions/runs/52205298277 completed successfully using pinned, vendored oracle files and an independent OpenSSL verifier. It treated each selected paragraph's final word or final four words as an independent scope, then uppercased first occurrences of each target identity character, preserving multiplicity.
Scopes: whole chapter (273), Satoshi Code (72), non-THOASIM initials (93), F/W initials (41), three authored FFWW quartets (12), embedded Finney F/F/W/W paragraphs (4). Identities: HALFINNEY, THOMAS, SATOSHI, HAROLDTHOMASFINNEY. Two modes: tail-window first-occurrence only and same plus Stage-One first/last paragraph-edge flips. Both joins and indices 0-5.
Coverage: 96 hypotheses, 1,152 new derivations. The final independent verifier rechecked all result files, 3,144 addresses total: 0 mismatches, 0 target hits. Block2 tail-window partial-marking, Block29 exact AOI, Stage One vector and base MD5 gates passed.
This rejects only these explicit final-word/final-four-word scopes and target strings; it does not test every internal position in a final sentence or a selector not listed above.

## E-RBB-019 — section-boundary TENS / YINK / STNM sets
Workflow https://github.com/mardll/gsmg-research-hub/actions/runs/52205842537 succeeded.
The four lettered Satoshi Code sub-sections have:
- heading paragraph endings ¶176/182/209/215 = YINK;
- final paragraph endings ¶181/208/214/220 = TENS;
- embedded Hal Finney exception endings ¶231/232/233/235 = STNM.

Seven selector sets were tested (the three base sets, two TENS/YINK + Finney combinations, and two combinations including ¶236), using upper-final-only, Stage-One first-lower/final-upper, and lower-initial-only. Both LF-LF and CRLF-CRLF; BIP44 indices 0-5. Result: 42 candidate text serializations, 252 address derivations, zero hits. The overall independent verifier audited 3,396 addresses including all prior Reverse-Turing, identity, per-paragraph, per-sentence and tail-word families; 0 address mismatches, 0 escrow hits.
Interpretation: the endings are a real, text-defined pattern, but the three tested capitalization operations do not make the target. See E-RBB-019 record in experiments.jsonl.

## E-RBB-020 — priority follow-up: exact eight non-THOASIM paragraphs
Inside the Satoshi Code section ¶175-246, the exact eight paragraphs whose first alphabetic character is outside THOASIM are:
¶182, ¶209, ¶215, ¶231, ¶232, ¶233, ¶235, ¶236.
Their initials: BCDFFWWW.
Their final letters: INKSTNMH.
Those eight letters are an exact anagram of THINKSMN (not proof of intended interpretation). This set is grounded by the chapter's own sign-letter discussion and includes ¶236, which explicitly instructs the reader to look at the last letter of each relevant paragraph. The set without the final instruction paragraph is the 7-paragraph subset ending INKSTNM.
Next run uses these exact 8 and 7 paragraph sets only with the three existing edge operations and the six official BIP44 indices. No wordlist search. If negative, retain it as a rejected selector, but keep the anomaly as a clue-analysis lead; do not automatically generalize to every THOASIM complement in the entire chapter.

## E-RBB-020 — exact eight non-THOASIM exceptions / THINKSMN anagram
Within the Satoshi Code section ¶175-246, the eight paragraphs whose first alphabetic letters are outside THOASIM are ¶182, ¶209, ¶215, ¶231, ¶232, ¶233, ¶235 and ¶236.
- Initials: BCDFFWWW.
- Paragraph-final letters: INKSTNMH.
- Those eight letters are an exact anagram of THINKSMN.
- Excluding ¶236 (the paragraph that explicitly instructs the reader to inspect paragraph endings) leaves seven paragraphs with final letters INKSTNM.

The workflow https://github.com/mardll/gsmg-research-hub/actions/runs/52206147659 tested both the exact eight-paragraph set and the seven-paragraph subset without ¶236 under:
1. upper-final-only;
2. Stage-One first-letter-lower/final-letter-upper;
3. lower-initial-only;
both CRLFCRLF and LF-LF joins, BIP44 indices 0-5.

Result: 12 candidate text serializations, 72 derivations; independent verifier total across the full ledger 3,468 derivations; address mismatches=0; target hits=0. The simple edge-case transforms are therefore rejected for these exact selectors. The anagram itself remains an open structural clue, not evidence of a cryptographic hit or a proven target identity.

## Next strategy E-RBB-021 — interpret THINKSMN before another large search
Treat THINKSMN as a clue-derived string with preserved repeated N, not merely a free anagram:
- test it as a possible instruction phrase ("THINK S M N") against the local paragraph content, especially paragraphs discussing the Satoshi/Thomas mismatch, the M in Nakamoto and the I in Finney;
- locate the exact occurrences/positions of M and N within the relevant final words and first/last four-word windows;
- form one or two low-complexity predictions about which word instances or characters are marked;
- only then build a new candidate operation and run the wallet oracle across both joins and indices 0-5.
Do not test random anagrams or arbitrary permutations of the eight ending letters.

## E-RBB-021 — THINKSMN first-occurrence code probe
Workflow https://github.com/mardll/gsmg-research-hub/actions/runs/52206716552 completed successfully.
The exact anagram THINKSMN (preserving the repeated N) was used as a candidate identity code on two clue-derived paragraph selectors:
- exact eight non-THOASIM exceptions ¶182,209,215,231,232,233,235,236;
- seven-paragraph subset without the instruction paragraph ¶236.

Three independent text scopes were tested: the selected paragraphs as one ordered scope, each selected paragraph independently, and each selected paragraph's last four words. Two modes were tested: first-occurrence uppercasing, and the same operation plus Stage-One paragraph-edge flips. Both joins and indices 0-5 were tested.
Result: 12 candidate hypotheses, 24 text serializations, 144 address derivations, no hit. The full independent cryptographic verifier checked 3,612 addresses across all current families, with 0 mismatches and 0 escrow hits. Block2/YANG, Block29/AOI, Stage-One and base digest gates passed.

This rejects THINKSMN as a direct first-occurrence capitalization code for those scopes. It does not prove the anagram is meaningless. Do not permute it or generate random anagrams; the next task is to understand the roles of M and N from the adjacent explicit text, then predict a new selector or operation from a phrase actually in the chapter.

## E-RBB-022 — paragraph 15 2020 + paragraph 73 ppM / THOMAS probe (2026-12-28)
A source-driven small matrix tested whether the unique numeric-only paragraph 2020 points to two T edge positions in paragraph 73, while the planted interior M in ppM seeds a Block-29-style THOMAS name marking.

Verified source observations:
- Paragraph 15 is exactly 2020 and is the rewritten counterpart of the earlier Block-29 scene's Still 21st Century.
- Paragraph 73 begins with T and ends with t.
- An in-order THOMAS embedding exists inside paragraph 73: T in Tell, H in the, O in Aoi, M in ppM, A in again, S in sure. The M is already uppercase.
- The paragraph offsets are zero-based: T=1, H=38, O=61, M=84, A=86, S=154.

The dedicated workflow completed successfully: https://github.com/mardll/gsmg-research-hub/actions/runs/52230709856

Preflight:
- 273 paragraphs; all 10 internal Wattpad break tags were rendered consistently across the whole document.
- All eight known internal-break/outer-join base MD5 gates passed: none/space/LF/CRLF × LF-LF/CRLF-CRLF.
- The Stage-One MD5-to-address vector passed at index 0.

Five edge/name geometries were tested for each of the eight serialization combinations (40 candidates total):
1. Uppercase THOMAS marks H/O/A/S only (preserve T anchor and planted M).
2. Stage-One first-down/final-up on the whole paragraph 73.
3. The same edge operation on each of paragraph 73's two internal line segments.
4. Name marks plus paragraph-level edge transport.
5. Name marks plus line-level edge transport.

Result: 40/40 candidate derivations complete, no hit on either RBB target. A second independent BIP39/BIP32/P2PKH implementation recomputed all 40 addresses: 40/40, zero mismatches, zero escrow hits. Status: INDEPENDENT_PASS_NO_HIT.

This rejects only those five exact operational interpretations. The THOMAS character embedding remains an observed pattern, but it is not a solved answer and should not be promoted to a general name-mark rule without more evidence.

### Source correction: 2o2o is Block 20, not Block 16
A secondary research note cited the 2o2o burn-address string as a Block 16 example. The archived answer table and primary author post show it belongs to Quizchain2 Block 20: question string 1AndrewYangForPresident2o2o6zmPzd, answer burn address. Block 16's answer is HE4oBEK zF3. The connection to 2020/2o2o remains a corpus observation, but the block-number attribution is corrected to 20.

### Next strategic decision
Do not broaden this into arbitrary THOMAS or ppM case search. The five declared combinations are now closed. The highest-value remaining path is historical-source recovery for the July 23–30 2019 chapter and a direct comparison against the April 2019 archived first part; separately, inspect deliberate rewrite pairs around paragraphs 15–19 only if a precise operation can be derived from the text.

## E-RBB-023 — explicit M/I nonce-position probe
Paragraphs 189-190 do more than speak abstractly about nonces: they point to a specific M inside Nakamoto, the two following letters reversed to form TOM, and an I in Finney or the final II. A dedicated probe targeted these exact offsets:
- ¶189 M in Nakamoto at offset 69; following `ot` at offsets 70-71;
- ¶183 I in Finney at offset 31 and II at 96-97;
- ¶190 I in Finney at offset 83 and II at 121-122.

Six exact capitalization variants were tested (M only; M+I; MOT; MOT+I at either Finney location) across the four internal-break renderings and both LF-LF/CRLF-CRLF joins. All eight base digest gates and the Stage-One vector passed. Workflow https://github.com/mardll/gsmg-research-hub/actions/runs/52231430887 completed successfully: 48 candidate derivations, no hit. The separate OpenSSL/cryptography verifier recomputed all 48 addresses with zero mismatches and zero target hits. This closes direct uppercase-at-these-positions variants, not the semantic nonce/selector clue itself.

## E-RBB-024 — Fibonacci lead is from the first run, not RBB
The sentence about Fibonacci appears in `prior/wparts/720895205.txt`, which the external dossier identifies as the first-round log. It is under first-run Block 73 and says Fibonacci numbers also occur in that round's final Block 77. This must not be transplanted into the July Quizchain2 Real Big Block. The May first-run Block77 and the July second-round RBB are different puzzles. Fibonacci is quarantined as cross-round contamination absent a direct bridge.

## E-RBB-025 — direct Block-2 sentence-edge transfer already reported negative
The external `WORDPLAY_RULES_CATALOG.md` §5.1-5.3 documents the demo's sentence-level rule and reports applying sentence-initial sign selectors (including ITASM and nine other name/sign sets, plus complements) with first-down+last-up, first-down-only and last-up-only modes over both joins: 120 variants, no hits. The catalog also reports no four-consecutive-sentence FFWW/WFFW initial window. This is external negative evidence, not an independently rerun script in this branch; avoid repeating the exact family unless the source buffer or sentence splitting differs.

## Strategic decision after E-RBB-023 to E-RBB-025
The direct character readings of I/M and the direct sentence-level Block-2 transfer are both bounded negatives. The Fibonacci hint is first-run material and must be quarantined. The next high-value work is historical source forensics (especially July 23-30 2019) and judgment-led sign-set derivation from the exact Satoshi Code instructions. Do not expand arbitrary capitalization or import first-run Block77 clue formats.

## E-RBB-026 — Common Crawl historical-source index audit (inconclusive)
The CC-MAIN-2019-30 crawl window is 2019-07-15 through 2019-07-24, which could include the Wattpad page after its listed modification date (2019-07-23T23:12:04Z) and before the July 30 re-funding. Two GitHub Actions audits were run:
- Run 52232110475: exact `www.wattpad.com/720888559-second`, `https://www...`, wildcard host, and public storytext API lookups returned HTTP 504; the no-www URL returned 404 No Captures found.
- Run 52232551747: exact HTTPS returned 504, HTTP returned 502, and alternate `/story/720888559-second` returned 404 No Captures found.

No WARC capture was fetched. This is **not** a negative archive result: the canonical URL lookups failed at the index service. The current conclusion remains INDETERMINATE. Do not close the historical-source lead. A future attempt should use an alternate CC index route or a later crawl, rather than interpreting 504 as no capture.

Current public archive statement still says no public July 2019 copy has been produced; the old April browser save mentioned by @bulleteyedk has not received a public response as of the 2026-12-11 issue activity.


## E-RBB-027 — audit of the Satoshi Code 4+4 / Block-44 interpretation (2026-12-28)
The chapter's Satoshi Code section explicitly says to take the first four and last four words of the paragraph hinting at the solution, then displays two four-word phrases: “Today, Satoshi's real identity” and “I recognize the signs.” Its own gloss combines the first words into “Today, I” and the next three words into “Satoshi's real identity, recognize the signs.” This is direct primary-text evidence for a 4+4 reading instruction.

A separate community note on issue #39 proposes a larger “44-structure”: two sets of four with ciphertext/plaintext roles and the full Quizchain2 Block-44 private key as a link. The public Block-44 record identifies the solution as “good solution” and its WIF as `KzGXbUuHWqjgz2fo22ti5dy35Lz126UdXeurijEf7WDWGLqXAeif`. However, the chapter does not explicitly assign ciphertext/plaintext roles or say to use Block-44 WIF as a cipher key. The external RBB ledger reports Block-44 WIF suffix tests as negative (index 43/0/1, forward/reverse, multiple separators); a later comment lists its “44-lattice” among closed families but gives no reproducible specification. These are external reports, not independently reproduced here.

Conclusion: the 4+4 extraction is a verified clue; the cipher/WIF extension is underdefined and quarantined. No hash candidates were generated, because there is no deterministic mapping from the eight words and WIF to a text transform. Resume this lead only when the exact two ciphertext/two plaintext items per set and their mapping can be grounded in primary material. Do not run arbitrary WIF/cipher permutations.

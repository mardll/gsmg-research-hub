# Aoi RBB — strategy shift and verified run ledger (2026-12-28)

## Decision

Keep Aoi Real Big Block as the primary target, but stop expanding blind brute-force spaces until a new hypothesis is grounded in a primary clue or calibration. The present bottleneck is interpretation of the remaining Stage-Two twist / exact source transformation, not raw compute.

## Verified local Actions results

### S1 corrected 25-bit sweep

Workflow: https://github.com/mardll/gsmg-research-hub/actions/runs/52135906659

- 20/20 matrix jobs completed successfully.
- Each shard ran both CRLFCRLF and LFLF joins, with BIP44 address index 0.
- Total mask space: 2^25 = 33,554,432.
- Shards 0–18 each covered 1,677,721 masks; shard 19 covered 1,677,733.
- Ranges are contiguous, non-overlapping, and cover [0, 33,554,432).
- Each join therefore covered 33,554,432 masks; total = 67,108,864 address derivations.
- All 40 per-shard/join completion lines report hits=0.
- This is a bounded negative for the certified S1 transform over the 25 selected VIOL axes, the two tested joins, and index 0. It is not a negative for other transform families or indices 1–5.

### Other recent bounded runs

- Paragraph-edge: https://github.com/mardll/gsmg-research-hub/actions/runs/52137096954 — 100,394 candidate texts, 602,364 derivations across indices 0–5, zero hits. Precheck confirmed 273 paragraphs, 10 internal breaks, 17 trailing spaces and 6 NBSPs.
- Terminal-newline / whitespace probe: same workflow, 4,536 derivations, zero hits. It tested two whitespace treatments, three internal/join serialization recipes, three terminal suffixes and 42 masks.
- 44-residue lattice: https://github.com/mardll/gsmg-research-hub/actions/runs/52137092609 — 704 texts, 4,224 derivations, zero hits.
- Eight-item hypothesis run: https://github.com/mardll/gsmg-research-hub/actions/runs/52137531423 — cancelled. No conclusion may be drawn from it.

## Evidence-based strategy shift

1. **Stop treating the current Wattpad text as an unknown paragraph corpus.** The public record reports that 272/273 paragraph IDs match MD5 of stored paragraph text; the remaining duplicate “What?” ID is explained by Wattpad duplicate-ID salting. The chapter metadata reports last modification 2019-07-23, before the 2019-07-30 re-funding. This strongly constrains paragraph-content edits, though it does not prove every byte-level serialization used by the author.
2. **Treat the unresolved variable as the remaining Stage-Two twist and extraction rule.** Aoi's 2019-07-30 update says one twist was removed and the join changed to two line breaks. The chapter's own Satoshi-Code section directs attention to the FF/WW paragraphs and their final letters; the four final letters spell STNM. It also explicitly describes the FF/WW dedication and the first-four/last-four-word hint. This clue family deserves a formal reconstruction before more compute.
3. **Use same-week solved blocks as calibration, not guesses.** The public calibration PR #49 documents July 2019 blocks 56–75, with the funded address at index 0 and bare answer strings for the listed examples. Block 76's published answer is EMERGENCY TOMI climate EMERGENCY, also a useful nearby calibration. This raises the priority of index 0 and warns against automatically appending a link or TOMI field to the final chapter.
4. **Recover historical browser evidence where possible.** A Reddit participant reports having an April 15, 2019 browser save of the earlier Wattpad story part, including reader HTML, app.js and CSS. This is not the July final chapter, but can test how Wattpad rendered paragraph breaks and preserved whitespace. A July 22–31 capture or local copy of part 720888559 remains much more valuable.
5. **Keep the Block-76 solver / eight-item clue as an open lead.** Public issue #43 records an unanswered request for the exact Block 76 serialization/index convention. The prior eight-item run is cancelled and its model should be revised from the actual clue text before rerunning.

## Next work order

1. Complete a structured extraction worksheet for the FF/WW/STNM clue: identify each of the eight candidate items, define which are plaintext/ciphertext, and derive ordering from the text rather than assuming arbitrary permutations.
2. Reconstruct the role of the Block-44 key as a selector or link. Test both hypotheses separately: no link (consistent with removal of one twist and nearby bare-answer blocks) versus full Block-44 WIF link (only if the clue explicitly requires it).
3. Examine the April 2019 reader HTML/CSS archive if it becomes publicly available; separately search for a July 2019 local copy or screenshots.
4. Only after the candidate construction is deterministic, implement a small preflight and bounded sweep. Require Stage-One, Block-76, and Block-44 checks to pass before the full run.
5. Revisit BIP44 indices 1–5 only when the candidate family or external evidence justifies the additional compute.

## Guardrails

- A green Actions conclusion is not a puzzle solve.
- A negative result is valid only for the exact candidate space, serialization, index and code version recorded above.
- A solution requires an exact candidate-text match through the certified pipeline to the live address 14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W.


## Correction added 2026-12-28 — separate the two Block 77 puzzles

The earlier eight-item / Block-44-link hypothesis was imported from the **first-run Quizchain Block 77** thread dated 2019-05-03. That puzzle used eight items in two sets of four and the first-run Block-44 WIF. It is not the July 2019 Quizchain2 Real Big Block Stage Two, whose published question is the full Wattpad chapter and whose original announcement has no Format, TOMI, or link field. The prior RBB eight-item Actions run was cancelled; do not rerun it without a direct textual bridge from the July puzzle.

The chapter's "first four and last four words" clue is a different extraction instruction. The strongest reading is the first and last four words of the quoted Hal paragraph, echoed in the two quoted fragments immediately after the clue. See `research/AOI_RBB_CLUE_RECONSTRUCTION_20261228.md` for the detailed paragraph audit and exact group positions.

Also, the 272/273 Wattpad paragraph-ID verification establishes the current served paragraph text, not historical identity with Aoi's July 2019 editor buffer. The author explicitly noted that edits to her Wattpad stories can make their MD5 differ from the original puzzle text. Historical source-byte recovery remains a top priority.

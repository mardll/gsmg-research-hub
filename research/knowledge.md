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

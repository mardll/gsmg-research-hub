# Aoi RBB — Hypothesis-Driven Cryptanalysis Strategy
Date: 2026-12-28
Branch: aoi-rbb-strategy-shift-20261228

## Mission
Find a reproducible candidate for the July 2019 Quizchain2 Real Big Block (RBB) target. Do not optimize for reports, candidate volume, or wordlist size. Optimize for falsifiable hypotheses, verified experiments, and exact target reproduction.

Target validation remains strict: candidate serialized bytes -> MD5 -> BIP39 seed/passphrase derivation -> BIP44 address index and network/path must reproduce the official target exactly. No “solved” claim without independent reproduction.

## Operating model
Replace report-producing agents with a hypothesis-and-test loop:

1. Evidence intake: preserve source URL, retrieval time, raw bytes, encoding, paragraph/line boundaries, and confidence.
2. Hypothesis proposal: state a mechanism, evidence, assumptions, predicted output, and a falsifier.
3. Mathematical derivation: reduce the hypothesis to explicit sets, transformations, constraints, or equations before coding.
4. Minimal experiment: test the smallest discriminating case first, including known calibration vectors.
5. Independent reproduction: a second agent implements or verifies without copying the first implementation.
6. Update: record PASS/FAIL/INCONCLUSIVE, exact coverage, artifacts, and what the result changes.
7. Select next experiment by information gain per unit cost, not by raw candidate count.

## Agent roles
- **Cryptanalytic Lead:** owns the hypothesis ledger, prioritizes tests, and prevents duplicate or cross-puzzle work.
- **Mathematical Analyst:** derives candidate transformations and bounds; uses combinatorics, modular arithmetic, information theory, and constraint solving where justified.
- **Source/Forensics Investigator:** reconstructs historical July 23–30 source bytes and segmentation; distinguishes current Wattpad text from the original editor buffer.
- **Experiment Engineer:** writes deterministic, resumable, shard-safe tests with exact coverage accounting and calibration vectors.
- **Independent Falsifier:** independently reproduces results, searches for counterexamples, and audits hidden assumptions.
- **Learning Curator:** converts every experiment into structured machine-readable knowledge and blocks repeat runs over already-closed spaces.

Agents must produce testable hypotheses and executable experiments, not narrative status reports. Reports are only the compact audit trail of the experiment.

## Hypothesis contract
Every hypothesis must include:
- ID and concise statement.
- Supporting observations with source references.
- Explicit assumptions and uncertainty.
- Formal transformation or mathematical model.
- Predicted observable result.
- Smallest discriminating experiment.
- Calibration tests and expected outputs.
- Falsification condition.
- Search-space size and cost estimate.
- Duplicate/overlap check against prior experiments.
- Result, artifact hashes, coverage, and next decision.

A hypothesis without a falsifier or reproducible predicted output is not eligible for a brute-force run.

## Mathematical/cryptanalytic priorities
Prioritize these families only when tied to direct clue evidence:
1. **Segmentation and boundary model:** paragraph vs sentence vs hard-wrap vs line ending; derive candidate unit boundaries from Stage One and the Block 2 worked example.
2. **Transformation algebra:** case toggles as a binary vector over explicitly justified positions; test whether observed clue structures define a low-dimensional subspace, parity constraints, or a sparse support.
3. **Constraint propagation:** use known Stage One and Block 2 vectors to eliminate incompatible serialization/position models before large sweeps.
4. **Combinatorial model selection:** compare candidate rule families by explanatory power, degrees of freedom, and search cost; penalize arbitrary exceptions.
5. **Byte-level forensics:** distinguish Unicode code points, UTF-8 bytes, CRLF/LF, NBSP, trailing spaces, and historical text revisions. Hash exact bytes only.
6. **Cryptographic pipeline audit:** independently validate MD5 input bytes, BIP39 normalization/PBKDF2, passphrase assumptions, BIP32/BIP44 derivation, address encoding, and index range.

Do not expand wordlists or enumerate semantic phrases unless a primary clue establishes a specific lexical operation. Do not import May 2019 first-run Block77 / Block44 WIF mechanics into July 2019 Quizchain2 RBB without a direct bridge.

## Learning system
Maintain three append-only ledgers:
- `hypotheses.jsonl`: one record per hypothesis and revision.
- `experiments.jsonl`: one record per run, with code commit, input hash, parameters, calibration status, coverage, runtime, and result.
- `knowledge.md`: human-readable rules, confirmed facts, bounded negatives, unresolved questions, and next actions.

Required experiment statuses:
- **PASS:** predicted observation reproduced; hypothesis survives, not necessarily proven.
- **FAIL:** predicted observation absent under fully verified coverage; record the exact bounded space closed.
- **INCONCLUSIVE:** incomplete coverage, failed calibration, source uncertainty, or ambiguous output.
- **BUG:** harness or implementation invalid; invalidate dependent results and rerun after repair.

A failed experiment must update the ledger with: what was falsified, what remains possible, whether the failure was informative, and which follow-up test best separates remaining models. Never describe a bounded negative as a global impossibility.

## Experiment quality gates
Before any expensive run:
- Stage One calibration must reproduce MD5 `9dd2efb9bc976c2095bd534d7b8d431c` and address `19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN` at index 0.
- The 2019 Block 2 worked example must be reproduced byte-for-byte; explicitly resolve its LF/LF vs CRLF wording discrepancy.
- Unit tests cover Unicode normalization, UTF-8 byte lengths, line endings, empty/trailing lines, paragraph joins, and case toggles.
- Shards must be deterministic, disjoint, exhaustive over the declared domain, resumable, and have a final reconciliation of expected vs completed work.
- Independent verifier must recompute any hit from raw candidate bytes through the full wallet derivation pipeline.

## Current evidence constraints
- Current Wattpad chapter has 273 paragraphs; this does not prove the exact July 30, 2019 editor-buffer bytes.
- Current paragraph IDs matching MD5s establish current served text identity only, not historical puzzle input identity.
- Repeated FFWW/STNM structures and the “Today, Satoshi's true identity” / “I recognize the signs” passage are clue evidence to formalize, not a complete Stage Two algorithm.
- The eight-item / Block44 WIF format belongs to a distinct May 2019 first-run puzzle and is quarantined absent a direct July RBB link.
- Prior negative sweeps close only their declared transformations, serializations, and derivation indices. They must be imported into the duplicate/overlap filter, not generalized.

## First work package
1. Reconstruct the Stage One and Block 2 segmentation rules from raw source examples.
2. Inventory the 10 internal hard-wraps and whitespace anomalies in the current chapter, then compare against archived/historical versions.
3. Search specifically for a July 23–30 editor-buffer/export/cache artifact; treat the April browser save as an earlier baseline only.
4. Formalize competing boundary models and derive minimal tests that distinguish them.
5. Only after calibration and historical-byte confidence, run a bounded mathematical sweep over the best-supported transformation model.

## Success metric
The primary metric is an independently reproducible exact target hit. Secondary metrics are eliminated model classes, recovered historical source bytes, and verified coverage. Number of reports, keywords, candidate strings, or raw hashes is not a success metric.

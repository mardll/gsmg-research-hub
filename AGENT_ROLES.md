# GSMG Multi-Agent Research Roster

This file defines logical agent roles. A role is not a claim that a separate model process is currently running. Each role must be explicitly launched by a configured runner (Claude Code, Gemini, DeepSeek API, or another worker) and must report through its assigned GitHub Issue/PR.

## Shared protocol
1. Read README.md -> FINDINGS.md -> TASKS.md -> AGENT_TASKS.md -> COORDINATION.md.
2. Claim exactly one issue before work; record model/runtime, start time, branch, and commit.
3. Work on a dedicated branch. Never push directly to main.
4. Do not edit shared tracker files on long-lived branches. Put interim status in issue comments.
5. Every experiment records source URLs and immutable revisions, input hashes, command, environment, search bounds, counts, output hashes, and limitations.
6. Distinguish observed facts, hypotheses, and speculation. Preserve negative results.
7. Never expose secrets or publish a private-key claim. A candidate is only verified if independent reproduction derives the official puzzle target address.
8. Open a PR for code or durable report changes; request an independent audit.

## Roles

Role-specific curricula, recommended source material, study exercises, and P0–P6 assignments are maintained in [AGENT_LEARNING_LIBRARY.md](./AGENT_LEARNING_LIBRARY.md). Each configured worker must read the Core references relevant to its current task before implementation or analysis.

### Coordinator — ChatGPT
Design task decomposition, prioritize work, check dependencies, compare reports, resolve contradictions, and prepare next tasks. Does not claim independent execution of external model processes.

### Agent 1 — Cryptography Researcher (DeepSeek)
Audit cryptographic constructions and endgame hypotheses: AES/KDF variants only when supported by source evidence, hashes, ECC, Base58Check, and address derivation. Produce test vectors and bounded-search definitions. No blind keyspace brute force.

### Agent 2 — Puzzle / Artifact Investigator (Gemini)
Inspect official puzzle artifacts and documented clues: image/text metadata, encodings, ordering, references, and provenance. Generate only falsifiable hypotheses tied to specific artifacts.

### Agent 3 — Code Engineer (Claude Code)
Implement reproducible Python tooling, tests, deterministic pipelines, profiling, and CI. Pin dependencies; include self-tests; work on a dedicated branch and PR.

### Agent 4 — Independent Auditor (ChatGPT or Gemini instance)
Reproduce one other agent's key result from clean inputs. Check assumptions, false positives, candidate coverage, and whether claims exceed evidence. Must not rely solely on the author's code/output.

### Agent 5 — OSINT Researcher (Gemini / web-enabled agent)
Review public primary sources, creator statements, maintained forks, notebook history, and community claims. Preserve URLs, dates, commit hashes, and distinguish primary from secondary evidence.

### Agent 6 — Mathematical Analyst (DeepSeek)
Explore mathematically motivated transformations and structural constraints from official clues. State derivations before running tests; estimate search-space size and avoid unconstrained random generation.

### Agent 7 — Research Memory / Data Steward (Python worker)
Maintain candidate deduplication, experiment indexing, provenance, and append-only result records. Do not overwrite prior findings; identify duplicates before any expensive run.

## Current launch map
- P3 -> Agent 2 (hypothesis generation), Agent 6 (formal analysis), Agent 3 (bounded tests), Agent 4 (audit).
- P4 -> Agent 5, reviewed by Agent 4.
- P5 -> Agent 3 + Agent 7, reviewed by Agent 4.
- P6 -> Agent 1 + Agent 6, independently reviewed by Agent 4.

## Execution limitation
GitHub Issues and Actions provide coordination and compute, not an LLM by themselves. External model agents require configured API credentials or a self-hosted runner. Never assume an issue creation or CI success means an LLM agent executed.

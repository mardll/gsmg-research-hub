# GSMG Multi-Agent Research Roster

This file defines six specialist roles, six independent OpenAI API worker profiles, and supporting coordinator/data-steward functions. A logical role is not a claim that a separate process is currently running. API workers are launched only by the **GSMG ChatGPT Research Agents** GitHub Actions workflow after the repository secret is configured.

## Shared protocol

1. Read README.md → FINDINGS.md → TASKS.md → AGENT_TASKS.md → COORDINATION.md.
2. Claim exactly one issue before work; record the model/runtime, start time, branch, and commit.
3. Work on a dedicated branch for code or durable report changes. Never push directly to main.
4. The API research workflow is report-only: it can read repository context and post comments to assigned Issues, but it cannot edit files or create commits.
5. Every experiment records source URLs and immutable revisions, input hashes, command, environment, search bounds, counts, output hashes, and limitations.
6. Distinguish observed facts, hypotheses, and speculation. Preserve negative results and do not overstate bounded searches.
7. Never expose secrets or publish a private-key claim. A candidate is only verified if an independent reproduction derives the official puzzle target address.
8. Open a PR for code or durable report changes; request an independent audit.

## Seven logical roles

### Coordinator — ChatGPT session
Design task decomposition, prioritize work, check dependencies, compare reports, resolve contradictions, and prepare next tasks. This interactive coordinator is not counted as an independent API worker.

### Agent 1 — Cryptography Researcher
Primary profile: **GPT Cryptanalyst** (OpenAI API, default model gpt-6.2-sol; optional model override).
Audit cryptographic constructions and endgame hypotheses: AES/KDF variants only when supported by source evidence, hashes, ECC, Base58Check, address derivation, and search coverage. Produce test vectors and bounded-search definitions. No blind keyspace brute force.

### Agent 2 — Puzzle / Artifact Investigator
Primary profile: **GPT Puzzle Investigator** (OpenAI API, default model gpt-6.2-sol).
Inspect official puzzle artifacts and documented clues: image/text metadata, encodings, ordering, references, and provenance. Generate only falsifiable hypotheses tied to specific artifacts.

### Agent 3 — Code Engineer
Primary profile: **GPT Code Engineer** (OpenAI API, dedicated job).
Design reproducible Python tooling, tests, deterministic pipelines, profiling, optimization, and CI. The worker drafts proposed code/tests or unified diffs in its report. It is report-only and does not commit; a maintainer or authorized coding session applies reviewed changes on a dedicated branch and PR.

### Agent 4 — Independent Auditor
Primary profile: **GPT Independent Auditor** (OpenAI API, default model gpt-6.2-sol).
Reproduce another worker's key result from clean inputs. Check assumptions, false positives, candidate coverage, and whether claims exceed evidence. Treat model output as a review lead, not proof.

### Agent 5 — OSINT Researcher
Primary profile: **GPT OSINT Researcher** (OpenAI API, default model gpt-6.2-sol).
Review public primary sources, creator statements, maintained forks, notebook history, and community claims. Preserve URLs, dates, commit hashes, and distinguish primary from secondary evidence.

### Agent 6 — Mathematical Analyst
Primary profile: **GPT Mathematical Analyst** (OpenAI API, dedicated job).
Explore mathematically motivated transformations and structural constraints from official clues. State derivations before running tests; estimate search-space size and avoid unconstrained random generation.

### Supporting function — Research Memory / Data Steward (not a seventh OpenAI worker)
Python utilities and reviewed append-only records.
Maintain candidate deduplication, experiment indexing, provenance, and append-only result records. Do not overwrite prior findings; identify duplicates before any expensive run.

## Six OpenAI API worker profiles

| Profile | Logical role | Default issue | Permission |
|---|---|---:|---|
| GPT Cryptography Researcher | Agent 1 — Cryptography | #1 / P0 (related #12 / P6) | Read context + comment |
| GPT Puzzle Investigator | Agent 2 — Puzzle / Artifact | #9 / P3 | Read context + comment |
| GPT Code Engineer | Agent 3 — Code | #11 / P5 | Read context + comment; proposes patches only |
| GPT Independent Reviewer | Agent 4 — Independent review | #11 / P5; inspects PR #13 | Read context + comment |
| GPT OSINT Researcher | Agent 5 — OSINT | #3 / P2 (related #10 / P4) | Read context + comment |
| GPT Mathematical Analyst | Agent 6 — Mathematics | #12 / P6 (related #9 / P3) | Read context + comment |

All six profiles use one repository secret, \`OPENAI_API_KEY\`, through the OpenAI Responses API with web search. Each is a separate GitHub Actions job and prompt. The \`all\` option runs all six concurrently; each can also be selected independently.

Every job receives \`AGENT_LEARNING_LIBRARY.md\` as prompt context and must consult the assigned Core references, cite the sources it actually used, explain a concept applied to the task, and disclose inaccessible sources. Merely having a URL in the context is not evidence of reading.


## Execution limitation

GitHub Issues and Actions provide coordination and compute, not an LLM by themselves. The Six specialist API workers require the `OPENAI_API_KEY` secret and a manual workflow dispatch. The Code Engineer is report-only and supplies proposed patches; code changes still require a maintainer/authorized coding session and PR review. Never assume an issue update or deterministic CI success means an LLM agent executed. Dashboard live status requires a genuine worker heartbeat; never fabricate one.

# GSMG Multi-Agent Research Roster

This file defines seven logical research roles and four independent OpenAI API worker profiles. A logical role is not a claim that a separate process is currently running. API workers are launched only by the **GSMG ChatGPT Research Agents** GitHub Actions workflow after the repository secret is configured.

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
Supported by the GPT Independent Auditor profile for code review and by the human/maintainer or a separately authorized coding session for changes.
Design reproducible Python tooling, tests, deterministic pipelines, profiling, and CI. Pin dependencies, include self-tests, and submit changes through a dedicated branch and PR. The report-only API worker does not commit code.

### Agent 4 — Independent Auditor
Primary profile: **GPT Independent Auditor** (OpenAI API, default model gpt-6.2-sol).
Reproduce another worker's key result from clean inputs. Check assumptions, false positives, candidate coverage, and whether claims exceed evidence. Treat model output as a review lead, not proof.

### Agent 5 — OSINT Researcher
Primary profile: **GPT OSINT Researcher** (OpenAI API, default model gpt-6.2-sol).
Review public primary sources, creator statements, maintained forks, notebook history, and community claims. Preserve URLs, dates, commit hashes, and distinguish primary from secondary evidence.

### Agent 6 — Mathematical Analyst
Works with the GPT Cryptanalyst and GPT Puzzle Investigator profiles.
Explore mathematically motivated transformations and structural constraints from official clues. State derivations before running tests; estimate search-space size and avoid unconstrained random generation.

### Agent 7 — Research Memory / Data Steward
Python utilities and reviewed append-only records.
Maintain candidate deduplication, experiment indexing, provenance, and append-only result records. Do not overwrite prior findings; identify duplicates before any expensive run.

## Four OpenAI API worker profiles

| Profile | Issue | Logical roles served | Permission |
|---|---:|---|---|
| GPT Cryptanalyst | #1 / P0 | Agents 1 and 6 | Read context + comment |
| GPT OSINT Researcher | #3 / P2 | Agent 5 | Read context + comment |
| GPT Puzzle Investigator | #9 / P3 | Agents 2 and 6 | Read context + comment |
| GPT Independent Auditor | #11 / P5 | Agents 3, 4, and 7 review | Read context + comment |

All four profiles use one repository secret, `OPENAI_API_KEY`, through the OpenAI Responses API. Their model settings can be overridden individually with GitHub Actions Variables. The four jobs can run separately or in parallel.

## Execution limitation

GitHub Issues and Actions provide coordination and compute, not an LLM by themselves. The API workers require the `OPENAI_API_KEY` secret and a manual workflow dispatch. Never assume an issue update or deterministic CI success means an LLM agent executed. Dashboard live status requires a genuine worker heartbeat; never fabricate one.

# Six ChatGPT / OpenAI API research agents

This repository runs six independent, role-specific OpenAI API workers through GitHub Actions. They share one OpenAI API key but each has a separate prompt, learning track, issue assignment, model override, and report.

These are API workers, not six ChatGPT subscription conversations. ChatGPT subscription usage and OpenAI API usage are billed separately. API calls can incur charges.

## Agent roster

| Agent | GitHub issue | Role | Default model |
|---|---:|---|---|
| 1 — GPT Cryptography Researcher | #1 | AES, SHA-256, KDF, ECC, decryption claims | gpt-6.2-sol |
| 2 — GPT Puzzle Investigator | #9 | Official clues, artifacts, Third Door hypotheses | gpt-6.2-sol |
| 3 — GPT Code Engineer | #11 | Python scripts, tests, reproducibility, optimization | gpt-6.2-sol |
| 4 — GPT Independent Reviewer | #11 | Independent code/evidence audit; PR #13 | gpt-6.2-sol |
| 5 — GPT OSINT Researcher | #3 | Maintained forks, creator sources, archives, provenance | gpt-6.2-sol |
| 6 — GPT Mathematical Analyst | #12 | Formal derivations, finite fields, search-space analysis | gpt-6.2-sol |

All six use the OpenAI Responses API with the built-in web search tool. Their roles, assignments, and learning references are separate.

## Learning and source requirements

The six agents receive AGENT_LEARNING_LIBRARY.md in the prompt context. Each role has Core and Further Study references. Every run is explicitly instructed to:
1. consult the role's relevant official/primary Core references using web search;
2. cite the exact sources actually consulted and relevant section/concept;
3. explain at least one concept applied to the current GSMG task;
4. disclose sources it could not access;
5. turn learning into a reproducible test, provenance record, or falsifiable bounded hypothesis.

A link in a prompt does not prove the source was opened or understood. The report must state what the worker actually consulted. The learning library contains NIST/IETF/OpenSSL/Bitcoin standards, MIT courses, SageMath, Python/pytest/Hypothesis, puzzle/cryptogram resources, Bellingcat, Internet Archive, GitHub REST, and blockchain API references.

## 1. Create an OpenAI API key

Create an API key in the OpenAI developer platform:

https://platform.openai.com/api-keys

API billing is separate from ChatGPT plan billing. Review API usage and limits before running all six:

https://platform.openai.com/settings/organization/billing/overview

## 2. Add one GitHub Actions secret

Open:
https://github.com/mardll/gsmg-research-hub/settings/secrets/actions

Select New repository secret and add:

- Name: OPENAI_API_KEY
- Secret: your OpenAI API key

Paste the key only into GitHub's secret-value field. Never put it in chat, an Issue, a pull request, workflow YAML, committed files, or logs. The repository and dashboard do not need to know the key value.

## 3. Optional model overrides

The default for every role is gpt-6.2-sol, a current OpenAI API model suited to multi-step work. For more demanding coding/research/audit tasks, you may use gpt-6.3-astra for a selected role if it is available to your API project and the higher usage cost is acceptable.

Set optional variables under Settings → Secrets and variables → Actions → Variables:

- OPENAI_MODEL_CRYPTO
- OPENAI_MODEL_PUZZLE
- OPENAI_MODEL_ENGINEER
- OPENAI_MODEL_REVIEWER
- OPENAI_MODEL_OSINT
- OPENAI_MODEL_MATH

Do not create these variables unless you want to override the default. Check the current catalog and project access before changing model IDs:

https://developers.openai.com/api/docs/models

Model selection guidance:
https://developers.openai.com/api/docs/guides/model-selection

## 4. Run the agents

After saving OPENAI_API_KEY:

1. Open the repository Actions tab.
2. Select GSMG ChatGPT Research Agents.
3. Click Run workflow.
4. Choose main as the branch.
5. Choose one profile (crypto, puzzle, engineer, reviewer, osint, or math) for a small test, or choose all to run all six in parallel.
6. Click Run workflow again to start.

Workflow page:
https://github.com/mardll/gsmg-research-hub/actions/workflows/api-agents.yml

Default assignments:
- crypto → Issue #1 (also reads related Issue #12)
- puzzle → Issue #9
- engineer → Issue #11
- reviewer → Issue #11 and PR #13 patch
- osint → Issue #3 (also reads related Issue #10)
- math → Issue #12 (also reads related Issue #9)

A successful provider run posts a Markdown report to its assigned Issue and uploads a 30-day Actions artifact.

## 5. Permissions and code changes

The API jobs have read-only repository contents permission, Issues write permission for posting reports, and Pull Requests read permission for the reviewer to inspect PR #13. They cannot push commits or merge a PR.

The Code Engineer can propose full code, test cases, optimizations, or a unified diff in its report. A maintainer or authorized coding session must review and apply the proposal on a separate branch, run CI, and open/merge a PR. The Independent Reviewer must not claim that tests were executed unless a real CI run proves it.

## 6. Verify results

Each successful job should show:
- its distinct agent name and OpenAI model;
- an API-generated Markdown report and request ID;
- an issue comment on its assigned GitHub Issue;
- a completed successful GitHub Actions job;
- cited sources and a short learning note describing what was consulted and applied.

A missing OPENAI_API_KEY means the secret was not added or its name differs. HTTP 401/403 typically indicates a key, project, model-access, or billing issue. HTTP 429 indicates a rate or quota limit. The script intentionally does not print API response bodies or credentials.

## Research integrity

API reports are independent leads, not verified puzzle solutions. Each report must distinguish facts, inferences, and speculation; cite sources; state the exact tested scope; and avoid repeating known negative searches. Any proposed candidate must pass local tests and independent reproduction before it can be treated as a finding.

The workflow is on-demand, not continuous. Dashboard live status requires a genuine heartbeat from a running worker; merely adding an API key or starting a workflow must not be displayed as a permanent live agent.

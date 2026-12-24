# ChatGPT / OpenAI API research agents

This repository uses four independent, role-specific OpenAI API calls through GitHub Actions. They all use one OpenAI API key, but each has a separate prompt, issue assignment, model setting, run log, and report.

These are API workers, not four ChatGPT subscription conversations. ChatGPT subscription usage and OpenAI API usage are billed separately. API calls can incur charges.

## Agent roster

| Agent | GitHub issue | Scope | Default model |
|---|---:|---|---|
| GPT Cryptanalyst | #1 | P0: audit AES search coverage and cryptographic verification | `gpt-6.2-sol` |
| GPT OSINT Researcher | #3 | P2: inspect maintained fork, primary sources, and provenance | `gpt-6.2-sol` |
| GPT Puzzle Investigator | #9 | P3: find authenticated clues and falsifiable Third Door hypotheses | `gpt-6.2-sol` |
| GPT Independent Auditor | #11 | P5: audit candidate-deduplication tool and tests | `gpt-6.2-sol` |

All four use the OpenAI Responses API with the built-in web search tool. Each agent is report-only: it may read repository context and post its report as a GitHub Issue comment, but it cannot commit or edit repository files.

## 1. Create an OpenAI API key

Create an API key in the OpenAI developer platform:

https://platform.openai.com/api-keys

API billing is separate from ChatGPT plan billing. Check API billing and usage limits before running agents:
https://platform.openai.com/settings/organization/billing/overview

## 2. Add one GitHub Actions secret

Open:
https://github.com/mardll/gsmg-research-hub/settings/secrets/actions

Select **New repository secret** and add:

- Name: `OPENAI_API_KEY`
- Secret: your OpenAI API key

Paste the key only into GitHub's secret-value field. Never put it in chat, a GitHub Issue, a pull request, workflow YAML, committed files, or logs. The repository and dashboard do not need to know the key value.

## 3. Optional model overrides

The default model is `gpt-6.2-sol` for all four roles, selected as a balance of reasoning ability and API cost. You can override models under **Settings → Secrets and variables → Actions → Variables**:

- `OPENAI_MODEL_CRYPTO`
- `OPENAI_MODEL_OSINT`
- `OPENAI_MODEL_PUZZLE`
- `OPENAI_MODEL_AUDITOR`

For example, use `gpt-6.3-astra` for a more demanding cryptanalysis or independent audit, provided the model is available to your API project. Model identifiers and prices can change; check the current model catalog before changing them:
https://developers.openai.com/api/docs/models

## 4. Run the agents

After saving `OPENAI_API_KEY`:

1. Open the repository **Actions** tab.
2. Select **GSMG ChatGPT Research Agents**.
3. Click **Run workflow**.
4. Choose `main` as the branch.
5. Choose one agent (`crypto`, `osint`, `puzzle`, or `auditor`) for a small first test, or choose `all` to run all four in parallel.
6. Click **Run workflow** again to start.

The default assignments are fixed to existing Issues #1, #3, #9, and #11. A successful run posts a Markdown report to its issue and uploads a 30-day Actions artifact.

Workflow page:
https://github.com/mardll/gsmg-research-hub/actions/workflows/api-agents.yml

## 5. Verify results

A successful job should show:
- the model name and provider as OpenAI API;
- a generated report artifact;
- a corresponding comment on its assigned GitHub Issue;
- a completed successful GitHub Actions job.

Missing `OPENAI_API_KEY` means the repository secret was not added or its name differs. HTTP 401/403 typically indicates a key, project, model-access, or billing issue. HTTP 429 indicates a rate or quota limit. The script intentionally does not print API response bodies or credentials.

## Research integrity

API reports are independent leads, not verified puzzle solutions. Each report must distinguish fact, inference, and speculation, cite sources, state the exact tested scope, and avoid repeating known negative searches. Any proposed candidate must pass local tests and independent reproduction before it can be treated as a finding.

The workflow does not run continuously. It is manually dispatched, and agents are not shown as live in the dashboard until a real worker heartbeat mechanism is implemented and actually reports one.

# API agent setup

This repository can run three external model APIs in parallel through GitHub Actions.

| Agent | Required secret | Default model | Role |
|---|---|---|---|
| DeepSeek | DEEPSEEK_API_KEY | deepseek-flash | Cryptography and mathematical analysis; web search |
| Gemini | GEMINI_API_KEY | gemini-3.8-flash | Puzzle artifacts and OSINT; Google Search grounding |
| Claude | ANTHROPIC_API_KEY | claude-opus-5-6 | Independent audit; Anthropic web search |

The existing Claude Code workflow in gsmg-multi-agent.yml remains the coding worker. It can use this same ANTHROPIC_API_KEY or its existing OAuth/Federation options.

## 1. Create API keys

- DeepSeek: https://platform.deepseek.com/
- Gemini: https://aistudio.google.com/app/apikey
- Claude: https://console.anthropic.com/settings/keys

API usage and billing are managed by each provider separately. Configure spending limits or usage alerts before running all three agents.

## 2. Add GitHub Actions secrets

Open https://github.com/mardll/gsmg-research-hub/settings/secrets/actions

Choose New repository secret and add these exact names individually:

1. DEEPSEEK_API_KEY
2. GEMINI_API_KEY
3. ANTHROPIC_API_KEY

Paste each key only into GitHub's secret-value field. Never paste API keys into a chat, issue, pull request, workflow file, committed .env, or logs. GitHub does not display saved secret values again.

## 3. Optional model overrides

Under Settings → Secrets and variables → Actions → Variables, optionally create:

- DEEPSEEK_MODEL (default deepseek-flash)
- GEMINI_MODEL (default gemini-3.8-flash)
- ANTHROPIC_MODEL (default claude-opus-5-6)

Use model identifiers enabled for your provider accounts. Defaults are based on the providers' current official API documentation when this integration was prepared.

## 4. Run the agents

After this change is merged into main:

1. Open the repository Actions tab.
2. Select GSMG external API agents.
3. Select Run workflow.
4. Enter an existing issue number, such as 9, 10, 11, or 12.
5. Choose all to run the three models in parallel, or select one provider.
6. Start the workflow.

Each successful provider posts a Markdown report as a comment on the issue and uploads an artifact. The API agents receive project documents and issue context, but do not get permission to edit repository files. Claude Code's existing action remains the coding worker.

## 5. Verify and troubleshoot

A successful run creates a report and an issue comment. A missing-secret error means the secret name was not added exactly. HTTP 401/403 generally indicates an invalid key, model access, or account entitlement; HTTP 429 indicates a rate or quota limit. Never include a raw key in diagnostic output.

## Important limits

- This is an API-backed on-demand runner, not three continuously running background agents.
- DeepSeek web tools, Gemini Google Search grounding, and Anthropic web search are enabled in the API requests.
- API usage may incur provider charges. Review each provider's usage dashboard.
- Reports are research leads, not verified puzzle solutions. Human review and independent reproduction remain required.

# gsmg-research-hub

Shared workspace for ongoing research on the GSMG.io 5 BTC puzzle (and related leads), meant to let different AI sessions and tools pick up where a previous one left off instead of re-deriving everything from scratch.

## Required reading order

Anyone (human or AI agent) joining this project should read these files in order:

1. **[README.md](./README.md)** — project scope, repository layout, safety and research rules.
2. **[FINDINGS.md](./FINDINGS.md)** — narrative research status: what's been tested, what's ruled out, credibility notes on upstream sources.
3. **[TASKS.md](./TASKS.md)** — concise, prioritized work queue.
4. **[COORDINATION.md](./COORDINATION.md)** — coordination and merge-order rules before editing shared tracker files.

## ChatGPT-powered research agents

The four external-provider slots have been replaced by four role-specific OpenAI API agents. They share one repository secret (`OPENAI_API_KEY`) but work as separate GitHub Actions jobs with separate prompts and assignments:

- GPT Cryptanalyst — Issue #1 / P0.
- GPT OSINT Researcher — Issue #3 / P2.
- GPT Puzzle Investigator — Issue #9 / P3.
- GPT Independent Auditor — Issue #11 / P5.

See **[OPENAI_AGENTS_SETUP.md](./OPENAI_AGENTS_SETUP.md)** for API-key setup, billing notes, model settings, and run instructions. These are on-demand API workers, not continuously running ChatGPT subscription sessions. API use is billed separately from ChatGPT plans. Each agent is report-only and cannot write repository files.

## Live collaboration board

Open tasks are tracked as GitHub Issues so separate workers can report independently:

- [P0 — reproduce PR #93 joint AES sweep](https://github.com/mardll/gsmg-research-hub/issues/1)
- [P1 — run local oracle self-tests](https://github.com/mardll/gsmg-research-hub/issues/2)
- [P2 — audit the Naddiseo maintained fork](https://github.com/mardll/gsmg-research-hub/issues/3)
- [P3 — derive evidence-based Third Door hypotheses](https://github.com/mardll/gsmg-research-hub/issues/9)
- [P5 — candidate deduplication tooling](https://github.com/mardll/gsmg-research-hub/issues/11)

Current P0 evidence and limitations are recorded in [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md) and [EXPERIMENT_LOG.md](./EXPERIMENT_LOG.md). A bounded negative search is not a proof that every possible interpretation has been exhausted.

For multi-agent coordination and reproducible records, consult:
- **[COORDINATION.md](./COORDINATION.md)** — merge-order protocol and shared-file editing rules.
- [AGENT_TASKS.md](./AGENT_TASKS.md) — detailed roles, tasks, and acceptance criteria.
- [EXPERIMENT_LOG.md](./EXPERIMENT_LOG.md) — append-only experiment history.
- [AGENT_REPORT_TEMPLATE.md](./AGENT_REPORT_TEMPLATE.md) — standard report format.
- [AGENT_LEARNING_LIBRARY.md](./AGENT_LEARNING_LIBRARY.md) — role-based technical curriculum.

## Layout

- `scripts/` — reproducible oracle, API-runner, and research utilities.
- `wordlists/` — candidate words and phrases already tested.
- `reports/` — experiment and research reports.
- `dashboard/` — static project and agent-status dashboard.

## Ground rules

- Work only on the intentionally public GSMG.IO puzzle and its published artifacts; do not target unrelated wallets, accounts, or funds.
- Verify before trusting: upstream sources contain unverified or disputed claims. Re-derive or re-run anything load-bearing.
- Log every meaningful run in `EXPERIMENT_LOG.md`; retain negative results and provenance.
- Do not silently add candidates to wordlists or repeat existing candidate families.
- Do not publish a solution claim unless another reviewer can reproduce the complete derivation and the resulting public address matches the published puzzle target.

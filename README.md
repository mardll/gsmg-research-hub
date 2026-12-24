# gsmg-research-hub

Shared workspace for ongoing research on the GSMG.io 5 BTC puzzle (and related leads),
meant to let different AI sessions / tools pick up where a previous one left off instead
of re-deriving everything from scratch each time.

## Required reading order

Anyone (human or AI agent) joining this project should read these files in order:

1. **[README.md](./README.md)** — project scope, repository layout, safety and research rules.
2. **[FINDINGS.md](./FINDINGS.md)** — narrative research status: what's been tested,
   what's ruled out, credibility notes on upstream sources.
3. **[TASKS.md](./TASKS.md)** — concise, current prioritized work queue (P0–P3).

## Live collaboration board

Open tasks are tracked as GitHub Issues so independent agents can claim work and report separately:

- [P0 — reproduce PR #93 joint AES sweep](https://github.com/mardll/gsmg-research-hub/issues/1)
- [P1 — run local oracle self-tests](https://github.com/mardll/gsmg-research-hub/issues/2)
- [P2 — audit the Naddiseo maintained fork](https://github.com/mardll/gsmg-research-hub/issues/3)

Current partial reproduction: [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md). The known VIC decoder vector passes; the AES sweep remains unverified.

For multi-agent coordination, reporting, and experiment records, also consult:
- **[COORDINATION.md](./COORDINATION.md) — read this before opening a PR.** Merge-order
  protocol and the rule that's stopped repeated merge conflicts on the shared tracker
  files below (edit them only in your own PR's new entries, or when rebasing right
  before merge — not speculatively on a long-lived branch).
- [AGENT_TASKS.md](./AGENT_TASKS.md) — detailed AI-agent assignments, acceptance
  criteria, and division of labour across agent types (P0–P6; adds P4–P6 beyond the
  concise queue above).
- [AGENT_LEARNING_LIBRARY.md](./AGENT_LEARNING_LIBRARY.md) — role-specific learning
  paths and curated references for cryptography, puzzle solving, OSINT, mathematics,
  software engineering, independent review, and research data stewardship.
- [EXPERIMENT_LOG.md](./EXPERIMENT_LOG.md) — append-only reproducible experiment
  history, one entry per run.
- [AGENT_REPORT_TEMPLATE.md](./AGENT_REPORT_TEMPLATE.md) — standard report format for
  logging a run.
- [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md) — independent
  reproduction attempt of the disputed PR #93 cryptanalysis claim.

## Layout

- `scripts/` — oracle scripts that test a candidate password/phrase against the
  puzzle's known cryptographic gates (SalPhaseIon AES lock, third-door address).
- `wordlists/` — candidate passwords/phrases tested so far.
- `FINDINGS.md` — research findings and evidence.
- `TASKS.md` — concise project task queue.
- `AGENT_TASKS.md` — detailed multi-agent work assignments.

## Ground rules

- This is about *solving a long-published, intentionally-unlocked puzzle* (the creator
  invited the public to crack it; coins are a bounty). It is not about any account or
  address that isn't this puzzle's own.
- Verify before trusting: several upstream sources (see FINDINGS.md) contain
  unverified or disputed claims, including possible LLM-generated noise. Re-derive or
  re-run anything load-bearing rather than taking a claimed result at face value.
- Log every run in `EXPERIMENT_LOG.md` (not just successes) and summarize durable
  findings in `FINDINGS.md` — see `AGENT_TASKS.md`'s full ground rules for
  provenance/dedup/evidence-quality requirements. Don't silently add to the wordlists
  without logging why.
- Do not publish a solution claim unless another agent can reproduce the complete
  derivation and the resulting public address matches the published puzzle target.

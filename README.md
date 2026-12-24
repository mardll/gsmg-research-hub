# gsmg-research-hub

Shared workspace for ongoing research on the GSMG.io 5 BTC puzzle (and related leads),
meant to let different AI sessions / tools pick up where a previous one left off instead
of re-deriving everything from scratch each time.

Read in this order:
1. **[FINDINGS.md](./FINDINGS.md)** — narrative status as of 2026-12-24: what's been
   tested, what's ruled out, credibility notes on upstream sources.
2. **[AGENT_TASKS.md](./AGENT_TASKS.md)** — the live work queue: open tasks (P0–P6),
   suggested division of labour across agent types, and the claim protocol.
3. **[EXPERIMENT_LOG.md](./EXPERIMENT_LOG.md)** — append-only log, one entry per run;
   use **[AGENT_REPORT_TEMPLATE.md](./AGENT_REPORT_TEMPLATE.md)** as the entry format.

## Layout
- `scripts/` — oracle scripts that test a candidate password/phrase against the
  puzzle's known cryptographic gates (SalPhaseIon AES lock, third-door address).
- `wordlists/` — candidate passwords/phrases tested so far.

## Ground rules
- This is about *solving a long-published, intentionally-unlocked puzzle* (the creator
  invited the public to crack it; coins are a bounty). It is not about any account or
  address that isn't this puzzle's own.
- Verify before trusting: several upstream sources (see FINDINGS.md) contain
  unverified or disputed claims, including possible LLM-generated noise. Re-derive or
  re-run anything load-bearing rather than taking a claimed result at face value.
- Log every run in `EXPERIMENT_LOG.md` (not just successes) — see `AGENT_TASKS.md`'s
  full ground rules for provenance/dedup/evidence-quality requirements.

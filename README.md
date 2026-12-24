# gsmg-research-hub

Shared workspace for ongoing research on the GSMG.io 5 BTC puzzle (and related leads),
meant to let different AI sessions / tools pick up where a previous one left off instead
of re-deriving everything from scratch each time.

Read in this order:
1. **[FINDINGS.md](./FINDINGS.md)** — current status, what's been tested, what's
   ruled out.
2. **[TASKS.md](./TASKS.md)** — the work queue: open, independently-startable tasks,
   how to claim one, and how to log results so work doesn't get duplicated.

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
- Log sessions in FINDINGS.md, don't just silently add to the wordlists.

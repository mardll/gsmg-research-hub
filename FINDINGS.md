# GSMG.io 5 BTC Puzzle — Research Log

Status per 2026-12-24: **unsolved**, escrow address `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`
(prize now ~1.2563451 BTC after two halvings, not 5 BTC — last escrow check 2026-09-03
per floflo777/open-crypto-puzzles).

Target gates still open:
1. **Third door**: address `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9`, funded 2020-04-07 with
   no OP_RETURN message (unlike every other planted address in this puzzle). Preimage
   unknown. See `scripts/gsmg_third_door.py` (6 known constructions tried; >25M text
   candidates already tested by the community per analysis/tested.md in
   floflo777/open-crypto-puzzles, 0 match).
2. **SalPhaseIon lock** (final AES blob gating the escrow private key itself). See
   `scripts/gsmg_lock_oracle.py`. >11,000 passwords already tested across 40 readings,
   0 match (per that script's own docstring / the upstream repo it's ported from).

## What we tested this session (2026-12-23/24), 0 match on both gates

Ran `gsmg_new_candidates_2026-12-23.txt` (25 candidates: `jacquefresco`,
`giveitjustonesecond`, `secondanswer` + case/separator variants + a few concatenations)
through both oracles. Selftest passed on both scripts first. Result: 0 match on the
SalPhaseIon lock AND the third door.

**Important caveat on where those candidates came from**: they were pulled from a
GitHub repo `puzzlehunt/gsmgio-5btc-puzzle` (NOT the same as `floflo777/open-crypto-puzzles`,
which is what our two oracle scripts are actually ported from). A long-time contributor
(Naddiseo) commented on that repo that it is "abandoned and overrun with bot and
LLM-generated work" and redirected people to a fork elsewhere (fork not yet identified).
Two PRs there were checked in detail:

- **PR #68** ("gap analysis", chain4.bin pipeline): comes from an unverified comment,
  the PR itself says the final key was NOT found, and a reply reports a different
  reproduction (different hash, different file size) — i.e. internally disputed, do not
  trust without independent re-derivation.
- **PR #93** ("cryptanalysis of the unsolved SalPhaseIon/Cosmic Duality endgame"):
  the more serious attempt — proposes the gate is a VIC-cipher/straddling-checkerboard
  classical layer, uses index-of-coincidence to separate key vs payload fragments, and
  ships `joint_attack.py` which brute-forces alphabet/mapping/escape/transposition jointly,
  checked only against the real SHA-256 oracle (not an English-language score). Commit
  log reports "4904 decode-forms tested, 0 hits". Still open/unmerged as of Dec 2026;
  outcome disputed by at least one commenter. **Worth independently re-running/verifying
  `joint_attack.py` rather than trusting the 0-hits claim at face value** — we have not
  done this yet.

**Takeaway**: treat `puzzlehunt/gsmgio-5btc-puzzle` candidate lists as low-confidence
(possible LLM noise) going forward. Prefer leads traceable to `floflo777/open-crypto-puzzles`
(analysis/tested.md, analysis/leads.md) or independently re-derived cryptanalysis (like
PR #93's method, if verified).

## Open next steps (not yet done)
- [ ] Pull PR #93's `joint_attack.py` + `cb2.py` and independently re-run against the
      real SalPhaseIon blob to verify the "0 hits" claim ourselves rather than trusting it.
- [ ] Identify and check the fork Naddiseo pointed contributors to (name not yet found).
- [ ] Third door: no new construction ideas this session; still only the 6 in
      `gsmg_third_door.py`.

## Files in this repo
- `scripts/gsmg_lock_oracle.py` — tests a candidate password against the SalPhaseIon
  AES blob (pure-Python port, no pip deps needed beyond stdlib `cryptography`).
  `--selftest`, `candidate`, or `--stdin < wordlist.txt`.
- `scripts/gsmg_third_door.py` — tests a text candidate under 6 known key-derivation
  constructions against the third-door address. `--selftest`, `candidate`, `--wordlist`,
  or `--stdin`.
- `wordlists/` — candidate passwords/phrases accumulated across sessions, all tested
  0 match unless noted otherwise above.

## Conventions for anyone (human or AI) continuing this work
- Always run `--selftest` on both scripts before trusting a wordlist run — confirms the
  crypto/EC code hasn't regressed.
- Before adding "new" candidates from a web source, `grep -i` them against everything in
  `wordlists/` first — duplicate testing wastes time (see 2026-12-23 entry above, most of
  those words were already present).
- Log every new testing session in this file (date, source of candidates, result,
  credibility notes on the source) rather than only in wordlist files — the wordlists
  don't record *why* a candidate was added or how trustworthy the source was.

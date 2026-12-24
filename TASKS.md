# Task board

Read `FINDINGS.md` first. This file is the work queue: discrete, independently-startable
tasks so multiple sessions (human or AI) can pick up work without duplicating it or
stepping on each other, since there's no real-time coordination — just commits to this
repo.

## How to use this board
1. Before starting, `git pull` and re-read this file — someone may have claimed or
   finished a task since you last looked.
2. Pick an `[ ]` (open) task with no `Claimed by:` line. Edit it to add
   `Claimed by: <your session name/id>, started <date>` and commit+push that alone
   first, so the claim is visible before you sink time into the work.
3. Do the work. Log *everything* you tried in `FINDINGS.md` (not just successes) —
   candidate lists, scripts, ruled-out approaches, with enough detail that someone else
   doesn't redo it.
4. When done, check the box `[x]`, add one line on the outcome, and commit+push.
5. If you have to stop partway, leave the claim line but add
   `Status: paused — <where you left off>` so the next session can resume instead of
   restarting.
6. Never mark a task done without a negative/positive result logged in FINDINGS.md —
   "I didn't get to it" is not a done task.

---

## Open tasks

### T1 — Independently verify PR #93's `joint_attack.py` "0 hits" claim
Pull `joint_attack.py` and `cb2.py` from
`puzzlehunt/gsmgio-5btc-puzzle` PR #93 ("Add cryptanalysis of the unsolved
SalPhaseIon/Cosmic Duality endgame"). Re-run it ourselves against the real SalPhaseIon
blob (`scripts/gsmg_lock_oracle.py` has the blob constants) rather than trusting the
PR's commit message. Confirm or refute the "4904 decode-forms tested, 0 hits" claim.
If the code doesn't run as-is, note exactly what broke — don't silently rewrite the
approach into something else and call it "verified."
**Acceptance:** FINDINGS.md entry stating whether the claim holds, with the actual
re-run output (or a clear explanation of why it couldn't be re-run).

### T2 — Find the fork Naddiseo redirected contributors to
A comment on `puzzlehunt/gsmgio-5btc-puzzle` (Naddiseo, 2026-08-20) said that repo is
abandoned/overrun with bot-generated content and pointed people to a fork. We haven't
identified which fork. Find it, assess whether it looks more credible (real commit
history, real discussion, no copy-paste LLM archive dumps), and summarize what it has
that we don't.
**Acceptance:** Either the fork's URL + an honest credibility read, or a logged
confirmation that it couldn't be found after a real search attempt.

### T3 — Mine floflo777/open-crypto-puzzles' own GSMG analysis files directly
We've only seen this repo's top-level summary table so far. It references
`analysis/tested.md` and `analysis/leads.md` for the GSMG puzzle specifically. Read
those files in full and extract: (a) any candidate or lead marked as NOT yet tried,
(b) the exact scope of what ">11,000 passwords / 40 readings" and ">25M text candidates"
actually covered, so we stop assuming and start knowing what's really been ruled out.
**Acceptance:** A short extract (quotes, not paraphrase of numbers) added to
FINDINGS.md of anything in those files not already reflected there.

### T4 — Third door: new key-construction ideas beyond the existing 6
`scripts/gsmg_third_door.py` only tries 6 constructions (sha256, raw padleft/padright,
bytes-reversed, bits-reversed padleft/padright, sha256(bits-reversed)). The address was
funded with no OP_RETURN message, unlike every other planted address — that's the one
structural anomaly nobody's explained. Research steganography/construction techniques
used elsewhere in this same puzzle's solved stages (Phase 1–3) for a pattern the creator
reused, rather than brute-forcing more generic constructions.
**Acceptance:** Either new construction(s) added to the script + tested (log result
either way), or a documented reasoning dead-end in FINDINGS.md.

### T5 — Candidate-dedup tooling
Right now avoiding duplicate testing relies on a manual `grep -i` someone has to
remember to run. Write a small script (`scripts/check_new_candidates.py`) that takes a
new candidate file, diffs it against everything already in `wordlists/`, and prints only
the genuinely new lines — so this stops depending on someone remembering the convention.
**Acceptance:** Script committed, used at least once to de-dupe a real candidate batch.

### T6 — Chain3/Chain4 pipeline from PR #68 — re-derive or retire
PR #68's chain4.bin pipeline is unverified and internally disputed (two different
reproductions gave different hashes/sizes). Rather than leaving it as an open question
forever: either re-derive it from scratch independently (Chain 1–3 outputs, the XOR
mask, the AES key construction) and settle which reproduction (if either) is right, or
conclude it's not reconstructable from public information and say so plainly so nobody
wastes more time on it.
**Acceptance:** FINDINGS.md verdict: "re-derived, matches reproduction X" / "re-derived,
matches neither, here's our own numbers" / "not reconstructable from available info,
here's why."

---

## Completed
*(move finished tasks here with outcome + date, don't delete history)*

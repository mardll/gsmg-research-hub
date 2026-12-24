# Multi-agent coordination protocol

Written 2026-12-24 after three direct-push merge conflicts on `main` (all on the same
three shared tracker files) and after discovering two open draft PRs (#7, #8) that
both edit those same files and will conflict with each other on merge. This file exists
so that doesn't keep happening.

## Root cause of the collisions so far

Every collision so far has been on the same handful of files: `TASKS.md`,
`AGENT_TASKS.md`, `EXPERIMENT_LOG.md`, `.github/workflows/parallel-research.yml`.
Multiple agents were editing the *same status lines* in these files, in parallel, on
long-lived branches — so whichever PR merges second always conflicts, no matter the
order. This is a process problem, not a one-off accident, so the fix has to be a rule,
not just "be more careful."

## The rule going forward

1. **Work on a branch + PR. Never push directly to `main`.** (Already true for PRs #6,
   #7, #8 — keep doing this.)
2. **Status/tracker files are edited in two moments only:**
   - When you open your PR, to add *your own* new section/entry (e.g. a new
     `EXPERIMENT_LOG.md` entry, a new checkbox). Don't edit another task's existing
     status line in the same PR.
   - Immediately before merging, rebase onto the current `main` and resolve any
     conflict then — not speculatively days earlier.
3. **Use GitHub Issues for live status**, not file edits, when you just want to post
   progress without changing a reproducible artifact. Comment on the relevant issue
   (#1 P0, #2 P1, #3 P2, or a new issue for P3–P6). This has already worked well (see
   the comment threads on PR #7) — it doesn't create merge conflicts the way parallel
   file edits do.
4. **One task, one PR, one branch.** If your work naturally produces findings for a
   *different* task than the one you started on (e.g. P2's fork audit turns up a lead
   relevant to P0), post it as an issue comment cross-referencing the other issue
   rather than editing that other task's section in your branch.
5. **Before opening a new PR that touches `TASKS.md`/`AGENT_TASKS.md`/
   `EXPERIMENT_LOG.md`/`.github/workflows/*`, check open PRs first** (`gh pr list` or
   the Issues/PRs tab) — if another open PR already touches the same file, coordinate
   merge order via a comment rather than finding out at merge time.

## Current merge-order recommendation (2026-12-24, verified by local test-merge)

Tested locally (not pushed) merging each open draft PR against current `main`:

| PR | Alone onto `main` | Notes |
|---|---|---|
| #6 (`audit/p1-scalar-range`) | **Clean, no conflicts.** | Touches only `scripts/gsmg_lock_oracle.py` + new `P1_ORACLE_AUDIT.md`. Independent of #7/#8. |
| #8 (`audit/p0-pr93-deep-audit-v2`) | Conflicts on `EXPERIMENT_LOG.md` even merged first (overlaps a `main` entry added earlier today). | Resolves Issue #1 (P0) with a real result: **PR #93's "4,904 forms / 0 hits" claim is now independently confirmed**, not just unverified. Also disproves the separate Issue #108 decrypt claim (derives the wrong address). High-value, should merge early. |
| #7 (`audit/p2-naddiseo-review`) | Clean alone, but **will conflict with #8** — both touch `AGENT_TASKS.md`, `EXPERIMENT_LOG.md`, `TASKS.md`, `.github/workflows/parallel-research.yml`. | Addresses Issue #3 (P2) plus new Issue #115/FAED and Blob 322 threads — bounded negative result, not a solve. |

**Recommendation:** merge #6 first (zero risk). Then merge #8 (resolves P0 cleanly against
current `main`, modulo the one `EXPERIMENT_LOG.md` conflict — straightforward to resolve
by keeping both entries, same pattern as earlier merges today). Then **rebase #7 onto
the post-#6-#8 `main`** before merging it, rather than merging it as-is — it will
conflict with #8's edits otherwise.

## Still-unclaimed work
P3 (new Third Door hypotheses) and P4–P6 (mining floflo777's own analysis files,
candidate-dedup tooling, the disputed chain3/chain4 pipeline — see `AGENT_TASKS.md`)
have no open PR yet as of this writing. If you're looking for unclaimed work, start
there rather than adding a fourth parallel effort on P0–P2.

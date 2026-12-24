# P4 — Audit of floflo777 GSMG research

Date: 2026-12-24
Reviewer / workstream: ChatGPT (coordinator; OSINT Researcher + Independent Auditor logical roles)
Target repository: `mardll/gsmg-research-hub`
Branch: `agent/p4-floflo-audit-chatgpt`

## Executive finding

The canonical GSMG notes in `floflo777/open-crypto-puzzles` already document a much broader negative search than the local task summary suggests. Do not repeat another generic textual/wordlist sweep. The 29-I/O-symbol lead is marked open by floflo's ledger, but a later cross-repository audit found it already reported as tested (Dead End #29) in `turjaun985123/gsmgiopuzzle` at commit `406ccc92142cb775541540026d0a35ef43122951`. It is therefore not a fresh experiment for this project. The remaining leads are the cipher-tool identification, tightly scoped reverse readings of remaining objects, dynamic candidate-generator replay, and reconciliation of the 11,473/40-reading status.

No new password, third-door preimage, or prize-key derivation was found in this audit.

## Pinned sources and provenance

Repository: https://github.com/floflo777/open-crypto-puzzles
Default branch: `main`
Pinned commit: `03b68070350814a8829de3726a454a3f43b42880`
Commit URL: https://github.com/floflo777/open-crypto-puzzles/commit/03b68070350814a8829de3726a454a3f43b42880

Files inspected at that exact commit:

| Path | Blob SHA |
|---|---|
| `1-big-prizes/gsmg-io-5btc-puzzle/README.md` | `3750a9243587983b8f91eac8ac7cb5b1ae5a41ae` |
| `1-big-prizes/gsmg-io-5btc-puzzle/analysis/tested.md` | `5c319b807b525be00d4340b273b8389c843ef4f5` |
| `1-big-prizes/gsmg-io-5btc-puzzle/analysis/leads.md` | `a0853516428e7d9f09a37eee235abe4de09e5119` |
| `1-big-prizes/gsmg-io-5btc-puzzle/clues/author-posts.md` | `bf8af1a5134474a68d722a69853a19887dfce833` |
| `1-big-prizes/gsmg-io-5btc-puzzle/puzzle.json` | `8f7bb39d623cf91273202a759deac7363924bdcb` |
| `1-big-prizes/gsmg-io-5btc-puzzle/data/planted-addresses.csv` | `4d129b77f7fed6e1a47e5e74e17ac3fa482fa52d` |

The pinned commit was the latest commit returned by the repository's commit search at the time of this audit (created 2026-12-23T13:50:09Z).

## Exact search-scope evidence

### Third Door textual constructions

`analysis/tested.md`, section 19, reports the following exact result:

> "Result: 25,504,681 candidates, 0 match."

The same section describes six families, including puzzle vocabulary/dictionary and short text windows; image text, numbers, and colour masks; permutations of image text; phase-2.1 substitutions and nearby coordinates; and prime/non-prime rank derivatives of digit objects. The reported negative includes positive-control witnesses. This is a bounded result for the listed constructions, not proof that every possible non-textual creator rule has been tested.

### Two AES locks and 40 plaintext readings

`analysis/leads.md`, section 2, says:

> "every plaintext with valid padding is read 40 ways"

It names the families as direct, reversed, bit-reversed, doubled, halved, and plus/minus-one modulo the curve order, before address comparison.

The same section says:

> "The 11,473 valid-padding plaintexts from sections 15 to 17 have been re-read that way, 0 match."

Important unit correction: **11,473 is described as valid-padding plaintexts, not 11,473 distinct password strings.** A padding-valid plaintext is an output of a decryption attempt; the number must not be relabelled as a count of unique passwords without a separate deduplication record.

### Internal inconsistency requiring clarification

At the same pinned commit, `analysis/tested.md` ends with an open follow-up:

> "Open follow-up, not yet done: re-read the 11,473 valid-padding plaintexts from lead 2"

This conflicts with `analysis/leads.md`, which says those same 11,473 plaintexts have already been re-read 40 ways with zero matches. The two files are in the same pinned commit. Until the maintainer clarifies which status is correct, record the 40-reading result as **claimed in leads.md but contradicted by the tested.md follow-up**, not as an independently settled fact.

This also means the existing `mardll/gsmg-research-hub/FINDINGS.md` wording ("11,000 passwords already tested across 40 readings") is imprecise. Suggested wording: "The upstream notes report 11,473 valid-padding plaintexts; leads.md says they were re-read through 40 readings, while tested.md still marks that replay as open. The unique-password count is not established by those statements."

## Untried or incompletely closed leads

The ranked list below is from `analysis/leads.md` at the pinned commit. It is compared against the current local `FINDINGS.md`, `AGENT_TASKS.md`, and repository code-search results for the specific lead phrases.

1. **Read the 29 dropped letters — externally reported negative; do not repeat by default.** floflo's pinned `leads.md` still lists this as open, but the later pinned `turjaun985123/gsmgiopuzzle/dead_ends.md` records Dead End #29 (2026-09-11): eight Third Door oracle constructions and sixteen lock decryptions, all negative. That is secondary research rather than a run I independently reproduced, so preserve the provenance qualification. No matching work was found in the local repository search.
2. **Identify the cipher tool used at every phase.** The source describes an author statement that the same software was used throughout and a Bifid default-period behavior that matches the puzzle. The tool is not named in the cited notes. The proposed test is to enumerate the identified tool's small cipher menu with its actual defaults against unexplained objects. No local report or implementation for this lead was found.
3. **Apply targeted reverse readings to the remaining objects.** The original `esrever` hint is already explained for the image URL, but the source proposes checking the 256-symbol object, both lock plaintexts, and the Dualite blob. Care is needed: `tested.md` section 18 already tested many substrings in raw/lower/upper/reversed forms, so any new work must state precisely which complete-object readings and binary/bit-order transformations were not included.
4. **Replay archived dynamic candidate generators.** The source says the 2026-07-28 appearance-filter bug affected 98 of 213 scripts. A first replay of literal strings (116,043 submissions) was negative, but dynamically constructed concatenations, permutations, and chained transforms were not included in that literal replay. This is the most expensive lead (hours to days) and should be staged script-by-script, with a fixed oracle and positive controls.
5. **Reconcile the 11,473 / 40-reading status.** This is a provenance and reproducibility task, not a new cryptanalytic hypothesis. Obtain the actual run artifact/log or repeat the transformation against the recorded 11,473 outputs if available. Do not count this as completed based solely on the conflicting prose.

## Post-audit duplicate check (2026-12-24)

The earlier draft of this report called the 29-I/O extraction the leading new P3 experiment. That recommendation is superseded by the cross-repository check documented in P3 PR #17. The secondary ledger's exact record is:

- Repository: `turjaun985123/gsmgiopuzzle`
- Commit: `406ccc92142cb775541540026d0a35ef43122951`
- Path: `dead_ends.md`
- Blob SHA: `c23925c01a376875581dc225ee339be8017294de`
- Section: `Dead End #29`
- Reported date: 2026-09-11
- Scope: 8 Third Door constructions + 16 lock attempts, all negative.

This workstream did not independently rerun those candidates. The correct status is **reported tested elsewhere; avoid duplication unless a reproducibility discrepancy is identified**.

## Comparison with mardll/gsmg-research-hub

- Local `FINDINGS.md` records a broad negative textual search and two oracle scripts, but it does not describe the 29 dropped-letter object, tool-menu identification, or dynamic generator replay in enough detail to establish that these leads were tested.
- Local `AGENT_TASKS.md` P3 asks for new Third Door hypotheses but does not explicitly name the 29 dropped-letter object or the cipher-tool menu.
- Local P4's original acceptance item asks for exact counts and untried leads; this report now supplies the pinned commit, blob IDs, exact counts, a discrepancy note, and a prioritized lead list.
- GitHub code search scoped to `mardll/gsmg-research-hub` returned no matches for `29 dropped letters`, `esrever GSMG final objects`, `11,473 valid-padding`, `cipher tool menu Bifid`, or `dynamic candidate generation GSMG`. This is a search result, not proof that no equivalent work exists under different wording.

## Recommended handoff

- **P3 (Third Door):** start with the 29 dropped letters because it is low-cost and tied to a precise known transformation. Recover the exact 285-character input from the pinned source artifact/script before attempting extraction; preserve original order and test only explicitly justified orderings.
- **P3/P6 (cryptanalysis):** identify the cipher software from the author statement and compare its actual defaults against the documented Bifid behavior.
- **Independent reviewer:** resolve the 11,473-plaintext contradiction before citing the 40-reading replay as a completed negative.
- **Later stage:** replay dynamic candidate-generation logic only after the exact source scripts, corrected oracle, and test witnesses are pinned.

## Evidence classification

- **Observed from pinned files:** commit and blob IDs; quoted counts and methods; documented open leads; contradiction between `leads.md` and `tested.md`.
- **Inferred:** cipher-tool identification and carefully bounded reverse readings may be higher-value than another unconstrained wordlist run, but the exact target objects and transformations still need to be specified. The 29-I/O extraction is no longer treated as untested.
- **Not tested by this workstream:** no candidate was submitted to the local oracle; no 285-letter stream was re-derived; no cipher tool or dynamic generator was executed; no puzzle solution was found.

## Source links

- [Pinned upstream README](https://github.com/floflo777/open-crypto-puzzles/blob/03b68070350814a8829de3726a454a3f43b42880/1-big-prizes/gsmg-io-5btc-puzzle/README.md)
- [Pinned tested ledger](https://github.com/floflo777/open-crypto-puzzles/blob/03b68070350814a8829de3726a454a3f43b42880/1-big-prizes/gsmg-io-5btc-puzzle/analysis/tested.md)
- [Pinned open leads](https://github.com/floflo777/open-crypto-puzzles/blob/03b68070350814a8829de3726a454a3f43b42880/1-big-prizes/gsmg-io-5btc-puzzle/analysis/leads.md)
- [Pinned public author-post index](https://github.com/floflo777/open-crypto-puzzles/blob/03b68070350814a8829de3726a454a3f43b42880/1-big-prizes/gsmg-io-5btc-puzzle/clues/author-posts.md)
- [Pinned puzzle manifest](https://github.com/floflo777/open-crypto-puzzles/blob/03b68070350814a8829de3726a454a3f43b42880/1-big-prizes/gsmg-io-5btc-puzzle/puzzle.json)
- [Secondary research, Dead End #29](https://github.com/turjaun985123/gsmgiopuzzle/blob/406ccc92142cb775541540026d0a35ef43122951/dead_ends.md)
- [Local P3 audit PR #17](https://github.com/mardll/gsmg-research-hub/pull/17)

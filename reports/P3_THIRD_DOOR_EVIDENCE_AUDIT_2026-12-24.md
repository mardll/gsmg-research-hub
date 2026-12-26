# P3 — Third Door hypothesis audit and deduplication

Date: 2026-12-24
Workstream: ChatGPT (logical Puzzle/Artifact Investigator + Mathematical Analyst; implementation/review roles performed as separate passes in this session)
Target repository: `mardll/gsmg-research-hub`
Branch: `agent/p3-third-door-chatgpt`
Target address: `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9`

## Executive result

**No new candidate family is justified by the currently available public, primary-source evidence.** I am deliberately not generating another wordlist or trying arbitrary colour/prime arithmetic. The source material itself says the Third Door is an unmessaged planted address whose preimage is unknown and that the remaining clue is likely a creator-specific rule applied to a non-textual object. But the one public-source document that explains the purported “Yellow / Blue / primes / zeroed out” hint does not provide a creator-authenticated message or exact object/operation. The source maintainer explicitly says Telegram is not publicly indexed and the quoted Telegram statements are not reproduced as primary records.

The practical result is a bounded handoff: preserve the non-textual clue as an unresolved research question, close the already-tested 29-letter I/O extraction as a duplicate lead, and require an authenticated object/rule before opening another test family.

## Target and exact creator-funded evidence

Pinned upstream source: `floflo777/open-crypto-puzzles`
Commit: `03b68070350814a8829de3726a454a3f43b42880`

- `data/planted-addresses.csv`, blob SHA `4d129b77f7fed6e1a47e5e74e17ac3fa482fa52d`, lists `1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9` as funded on **2020-04-07**, with `op_return=(none)`, `key=unknown`, and `preimage=unknown: the third door`.
- `clues/author-posts.md`, blob SHA `bf8af1a5134474a68d722a69853a19887dfce833`, records the 2020-04-07 unmessaged address. It also states that the author's Telegram group has no stable public URL and that this file does **not** quote the Telegram statements. The publicly archived 2020-11-12 phase page provides the creator's AES-256-CBC / SHA-256(password) convention for the later lock, but does not define the Third Door's non-text operation.
- `puzzle.json`, blob SHA `8f7bb39d623cf91273202a759deac7363924bdcb`, describes the unmessaged planted address as an exact offline oracle and says the still-open Third Door likely depends on “a rule of the creator's from early 2020 read on a non-textual object.” Its `last_updated` is 2026-09-03; do not treat it as a live record of experiments run after that date.

## Search scope already closed — do not repeat

At the pinned source commit:

1. `analysis/tested.md`, blob SHA `5c319b807b525be00d4340b273b8389c843ef4f5`, section 19, reports **25,504,681 candidates, 0 match** for the Third Door under six key constructions. The stated families include dictionary/text word windows and film text, `gsmg.io/` paths, image text/numbers, 12 colour masks of the 14×14 grid in five reading orders, permutations of image text, page-text hashes, the Phase 2.1 riddle/coordinates, and prime-rank derivatives of digit objects. Positive controls recovered known planted-address preimages.
2. The same file's cumulative section reports **335,724,615** negative candidate submissions across completed families 1–7 against the real address-comparison logic. Separately, sections 15–19 add **62,647,937** candidates against both locks and planted addresses, also negative with witnesses. These totals cover different task families and must not be conflated with the section-19 count.
3. The top-level `FINDINGS.md` in this repo had already recorded the >25M textual negative; the current P3 task explicitly excludes repeating that textual search.

## Cross-repository deduplication: 29 dropped I/O symbols

The upstream `analysis/leads.md` at the pinned 2026-12-23 source commit still labels the 29 symbols dropped from the 285-character stream to make the 256-symbol object as an open lead. That lead is no longer untested in the wider public research record.

Pinned secondary research:
- Repository: https://github.com/turjaun985123/gsmgiopuzzle
- Commit: `406ccc92142cb775541540026d0a35ef43122951`
- `dead_ends.md`, blob SHA `c23925c01a376875581dc225ee339be8017294de`
- `timeline.md`, blob SHA `e6eb27cfd6eed63789c40740ee6ad44a6f3f1a49`

Its `Dead End #29` records a 2026-09-11 option-1 execution:
- Source: even-position 285-character Bifid stream.
- Dropped symbols: I ×13 and O ×16, string `OOIIOOOIIOOIOIIOIOOOOIOIIOIOI`.
- Eight oracle constructions (SHA-256 forward/reversed, raw ASCII left/right padding, I/O-as-bits in both polarities and reversed) returned zero hits.
- Sixteen lock attempts (two 80-byte locks × two KDFs × four input forms) returned zero valid paddings.
- The record says extraction order and position order coincide in the single-pass deletion.
- Status recorded as falsified for the tested reasonable variants.

**Evidence limitation:** this is a pinned secondary research ledger, not the original executable/log bundle. I have not independently rerun those 24 submissions. Therefore mark this as “reported tested in another public repo; do not duplicate without a concrete discrepancy,” not as an independently reproduced negative. It is nevertheless enough to remove it from this workstream's proposed first experiment.

## Why I am not proposing a new colour/prime candidate yet

The upstream `analysis/leads.md`, blob SHA `a0853516428e7d9f09a37eee235abe4de09e5119`, describes the remaining idea as the creator's rules from an early-2020 window — “Yellow has a number and so does Blue”, “primes”, and “zeroed out” — read on a non-textual object.

The provenance gap is material:
- The public `clues/author-posts.md` explicitly says Telegram statements are not quoted there because the creator's group is not publicly indexed at a stable URL.
- `puzzle.json` repeats the broad conclusion (“a rule ... read on a non-textual object”) but does not identify the object, coordinate convention, numerical mapping, prime-index origin, or which characters must be zeroed.
- The already-tested section 19 includes many direct readings of the 14×14 image, its colour positions/sums/counts, masks, reading orders, prime-rank derivatives, and visible text. Rephrasing those same inputs as a new prime/colour wordlist would not be a genuinely new experiment.

A candidate family cannot be made falsifiable until the missing instructions specify at least:
1. the object (original 14×14 image, another page image, or a later binary/non-text artifact);
2. what receives the “Yellow” and “Blue” numbers (cell values, coordinates, colour counts, RGB channels, run lengths, or a different representation);
3. the indexing rule for prime positions (0- or 1-based and the sequence being indexed);
4. what “zeroed out” means (replace values, omit positions, or zero a bit plane);
5. how the resulting sequence is converted into a candidate key/preimage and which creator-known positive control it must recover.

Without these, the apparent search space is arbitrary and any number of candidate families could be invented after the fact. I did not call the local oracle or run candidate tests because there is no new pre-registered candidate to test.

## P3 disposition

This report satisfies the issue's reasoned-result acceptance path: **available evidence does not support a new, non-duplicated Third Door candidate family yet.**

Next evidence needed before reopening:
- A creator-authenticated 2020 Telegram message/export or dated original screenshot that supplies the “Yellow / Blue / primes / zeroed out” rule and names the object; or
- a public, immutable artifact that unambiguously encodes the same rule, plus a positive-control transformation that recovers one of the already-known planted addresses.

Until then:
- do not repeat the 25.5M textual family;
- do not repeat the 29-symbol I/O experiment;
- do not generate free-form colour/prime combinations;
- keep any future test bounded and log the exact candidate-generation rule before submission.

## Source links

- [Pinned puzzle manifest](https://github.com/floflo777/open-crypto-puzzles/blob/03b68070350814a8829de3726a454a3f43b42880/1-big-prizes/gsmg-io-5btc-puzzle/puzzle.json)
- [Pinned Third Door test ledger](https://github.com/floflo777/open-crypto-puzzles/blob/03b68070350814a8829de3726a454a3f43b42880/1-big-prizes/gsmg-io-5btc-puzzle/analysis/tested.md)
- [Pinned open leads](https://github.com/floflo777/open-crypto-puzzles/blob/03b68070350814a8829de3726a454a3f43b42880/1-big-prizes/gsmg-io-5btc-puzzle/analysis/leads.md)
- [Pinned author/source provenance note](https://github.com/floflo777/open-crypto-puzzles/blob/03b68070350814a8829de3726a454a3f43b42880/1-big-prizes/gsmg-io-5btc-puzzle/clues/author-posts.md)
- [Pinned planted-address table](https://github.com/floflo777/open-crypto-puzzles/blob/03b68070350814a8829de3726a454a3f43b42880/1-big-prizes/gsmg-io-5btc-puzzle/data/planted-addresses.csv)
- [Secondary research — Dead End #29](https://github.com/turjaun985123/gsmgiopuzzle/blob/406ccc92142cb775541540026d0a35ef43122951/dead_ends.md)

# Open puzzle priorities

Snapshot: 2026-12-25. Public bounty puzzles other than, and including, GSMG.

**Scope note:** `AGENT_TASKS.md` limits current agent work to GSMG. This file is a
survey for the repo owner to decide from; it does not change that rule.

**Verification level:** statuses and balances come from community repositories
(checks dated roughly August to December 2026). None was checked on-chain for this
file. Several of those repositories are copies of one another, so they are not
independent confirmation. USD figures are rough (BTC ~45k, ETH ~1.55k).

## Priority order

Ranked by what a laptop-class GPU plus AI analysis can contribute, then prize size.

| # | Puzzle | Prize | What remains | Next step |
|---|---|---|---|---|
| 1 | Guntis Vitolins 12-word seed | 8.61 ETH (~$13k) | clues + bounded compute | benchmark BIP39 to ETH derivation; read cheap leads |
| 2 | GSMG.io | 1.256 BTC (~$57k) | a new idea | only test new, sourced hypotheses (see TASKS.md) |
| 3 | Smith, Lyle & Moore Hunt #2 | 0.032 BTC (~$1.4k) | exact riddle answers | solve the three password pages |
| 4 | Brave New World collage (stsh_n) | 0.2 BTC (~$9k) | insight from the image | resume when there is a new clue |
| 5 | Arweave Puzzle #11 | 1 ETH (~$1.5k) | image analysis | backup |
| 6 | Corey Phillips "kitten passphrase" | ~0.01 BTC (~$450) | passphrase (listed as external info) | low priority |

## Public target addresses

| Puzzle | Address |
|---|---|
| Guntis Vitolins | `0x9C2F44EFAd0c1E852a09dF9939e6DaF061140CaF` |
| GSMG.io | `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` |
| SLM Hunt #2 | `bc1q0akdjvrc2csau2n3gyxa3xcq0fss852x997m9y` |
| Brave New World | `1KfZGvwZxsvSmemoCmEV75uqcNzYBHjkHZ` |

## Notes on #1 (Guntis)

- Six words are said to be hidden in the 2020-02-12 YouTube video and six in the
  linked mineshop.eu post.
- A sweep assuming two on-screen written words was sized at 114,415,893,900
  checksum-valid derivations (about 3 A100-days) and had **not been run** as of
  2026-12-09: <https://github.com/AppleLamps/open-crypto-puzzles/pull/28>
- At a hypothetical 20k derivations/s that is about 66 days. Measure first. The
  sweep can still miss if the word pool is wrong.
- Cheaper first: unread blog and mining-guide comments, and the author's
  "exact and order" reply.

## Deprioritised

- **Bitcoin Puzzle #71** (~7.1 BTC): at 85M keys/s the average search is about
  220,000 years.
- **Ballet/Bobby Lee, Bitaps Shamir, Aoi Nakamoto:** listed as waiting on outside
  information.
- **Peter Todd hash-collision bounties:** need a research breakthrough.

## Sources

- <https://github.com/floflo777/open-crypto-puzzles>
- <https://github.com/AppleLamps/open-crypto-puzzles>
- <https://privatekeys.pw/puzzles>

## Rules for contributors (human or AI)

- Only published bounty puzzles. No other wallets or accounts.
- Never commit private keys, seed phrases or API tokens to this public repo.
- Recheck the balance before any long run.
- Log what was tested, including negative results.

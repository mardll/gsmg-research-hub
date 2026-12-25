# Bountiful (Fe compiler bounty): local differential testing

Date: 2026-12-26. Result: **negative, no defect found.** This is a log of what was
tested, not proof that none exists.

Target: the 7 challenge contracts and the registry from `fe-lang/bountiful`
(commit 5137aa4, 2026-06-11), compiled with fe 26.1.0 (tag v26.1.0, built from source).

## What was run (all local, pyrevm; nothing sent to mainnet)

| Test | Size | Result |
|---|---|---|
| Static read of registry, Challenge/Lock packing, 4 game contracts | by hand | nothing found |
| Adjacency table in `game_util.fe` vs real 4x4 grid | 16 rows | 0 mismatches |
| `diff.py`: random moves incl. out-of-range indices (16..2^256-1) vs reference model, all 7 games | 4 seeds x 20,000 calls x 7 games | 0 divergences, parity never changed, never solved |
| `fuzz_calldata.py`: truncated/extended/junk calldata and low gas | 15,000 x 7 games | 0 illegal state changes |
| `registry_diff.py`: lock/move/claim/withdraw with block jumps and wrong deposits vs a model of the lock rules | 5 x 4,000 steps, Game and GameBitboard | 0 divergences, no claim succeeded |

Positive/negative controls (`diff.py` controls): a board one move from solved is
solved by `moveField(15)`; a non-adjacent move is rejected. Both pass for all 7.

## Not done

- Bytecode compiled here was **not compared with the mainnet deployments**
  (no RPC access in the sandbox). Needs `cast code <addr>` for each address in
  `deployments/1_25001932.json`. Sourcify does not cover GameBitboard and GameTrait.
- Only Game and GameBitboard went through the registry flow test.
- Reentrancy through `claim`'s raw call was reasoned about, not fuzzed. It cannot
  help without a game that reports solved.
- Registry path needs a game defect anyway: only admin-registered challenges pay.

## Run

    BOUNTIFUL_OUT=/path/to/contracts/out python3 diff.py 20000 11
    python3 fuzz_calldata.py 15000 21
    python3 registry_diff.py 4000 5

Needs `pyrevm pycryptodome`. Build contracts first with `fe build` (fe 26.1.0).

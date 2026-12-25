import random, sys
from diff import *

def run(name, n, seed):
    rnd = random.Random(seed)
    evm, g = setup(name, UNSOLVABLE)
    ref = UNSOLVABLE[:]; inv0 = invariant(ref); twod = name == "Game2D"
    legit = 0; junk_ok = 0
    sels = [sel("moveField(uint256)"), sel("moveField(uint256,uint256)"), sel("getBoard(uint256)"),
            sel("isSolved()"), b"\x00\x00\x00\x00", b"\xff\xff\xff\xff"]
    for step in range(n):
        e = ref.index(0); nb = [i for i in range(16) if ref_move(ref, i)]
        kind = rnd.randrange(7)
        s = rnd.choice(sels)
        if kind == 0:   data = b""
        elif kind == 1: data = s[:rnd.randrange(0,4)]
        elif kind == 2: data = s + bytes(rnd.randrange(256) for _ in range(rnd.randrange(0,31)))      # truncated arg
        elif kind == 3: data = s + w(rnd.choice(nb)) + bytes(rnd.randrange(256) for _ in range(rnd.randrange(1,100)))  # trailing junk
        elif kind == 4: data = s + bytes(rnd.randrange(256) for _ in range(rnd.randrange(0,100)))
        elif kind == 5: data = rnd.choice(sels[:2]) + w(rnd.choice(nb)) + w(rnd.choice(nb))
        else:           data = bytes(rnd.randrange(256) for _ in range(rnd.randrange(0,80)))
        gas = rnd.choice([5_000_000, 5_000_000, 60_000, 30_000, 25_000, 22_000, 100_000])
        try:
            out = evm.message_call(USER, g, calldata=data, gas=gas); ok = True
        except Exception: ok = False
        if ok: junk_ok += 1
        b = read_board(evm, g, name)
        if b != ref:
            cand = [ref_move(ref, i) for i in range(16)]
            if b in cand: ref = b; legit += 1
            else: return f"FINDING {name} step {step}: calldata={data.hex()} gas={gas} board={b} ref={ref}"
        if invariant(ref) != inv0: return f"PARITY CHANGED {name} step {step} calldata={data.hex()}"
        if solved(evm, g): return f"SOLVED {name} step {step} calldata={data.hex()}"
    return f"clean {name}: {n} malformed/low-gas calls, succeeded={junk_ok}, legit-moves-via-junk={legit}"

if __name__ == "__main__":
    for nm in GAMES: print(run(nm, int(sys.argv[1]), int(sys.argv[2])), flush=True)

#!/usr/bin/env python3
"""Differential test: compiled Fe 26.1.0 challenge contracts vs a reference 15-puzzle model.
Local only (pyrevm). Any divergence in accept/reject or in the resulting board is a finding."""
import random, sys, os
from pyrevm import EVM
from Crypto.Hash import keccak

OUT = os.environ.get("BOUNTIFUL_OUT", "contracts/out")
UNSOLVABLE = [1,2,3,4,5,6,7,8,9,10,11,12,13,15,14,0]
ONE_MOVE   = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,0,15]

def sel(sig):
    k = keccak.new(digest_bits=256); k.update(sig.encode()); return k.digest()[:4]
def w(x): return (x % (1 << 256)).to_bytes(32, "big")
def pack(b): return sum(v << (4*i) for i, v in enumerate(b))
def code(name): return bytes.fromhex(open(f"{OUT}/{name}.bin").read().strip())

def invariant(b):
    inv = sum(1 for i in range(16) for j in range(i+1,16) if b[i] and b[j] and b[i] > b[j])
    return (inv + b.index(0)//4) % 2

def ref_move(b, idx):
    """returns new board or None if the published rules reject it"""
    if idx > 15: return None
    e = b.index(0)
    ex, ey, x, y = e%4, e//4, idx%4, idx//4
    if abs(ex-x)+abs(ey-y) != 1: return None
    n = b[:]; n[e], n[idx] = n[idx], 0
    return n

def ref_move2d(b, row, col):
    if row > 3 or col > 3: return None
    return ref_move(b, row*4+col)

GAMES = ["Game","Game2D","GameEnum","GameBitboard","GameMonadic","GameNested","GameTrait"]
USER = "0x" + "11"*20

def setup(name, board):
    evm = EVM()
    evm.set_balance(USER, 10**21)
    val = evm.deploy(USER, code("DummyLockValidator") + w(0))
    g = evm.deploy(USER, code(name) + w(int(val,16)) + w(pack(board)))
    return evm, g

def call(evm, g, data):
    try:
        out = evm.message_call(USER, g, calldata=data, gas=5_000_000)
        return True, bytes(out)
    except Exception as ex:
        return False, str(ex)

def read_board(evm, g, name):
    res = []
    for i in range(16):
        data = sel("getBoard(uint256,uint256)") + w(i//4) + w(i%4) if name == "Game2D" else sel("getBoard(uint256)") + w(i)
        ok, out = call(evm, g, data)
        if not ok: return None
        res.append(int.from_bytes(out,"big"))
    return res

def solved(evm, g):
    ok, out = call(evm, g, sel("isSolved()"))
    return ok and int.from_bytes(out,"big") == 1

EDGE = [16,17,31,32,255,256,2**32,2**64,2**128,2**255,2**256-1]

def run(name, n, seed):
    rnd = random.Random(seed)
    evm, g = setup(name, UNSOLVABLE)
    ref = UNSOLVABLE[:]
    twod = name == "Game2D"
    inv0 = invariant(ref)
    stats = dict(ok=0, rej=0)
    for step in range(n):
        e = ref.index(0); nbrs=[i for i in range(16) if ref_move(ref,i)]
        r = rnd.random()
        if r < 0.6: idx = rnd.choice(nbrs)
        elif r < 0.85: idx = rnd.randrange(16)
        else: idx = rnd.choice(EDGE + list(range(16)))
        if twod:
            if idx < 16: row, col = idx//4, idx%4
            else: row, col = rnd.choice(EDGE+[0,1,2,3]), rnd.choice(EDGE+[0,1,2,3])
            data = sel("moveField(uint256,uint256)") + w(row) + w(col)
            exp = ref_move2d(ref, row, col)
        else:
            data = sel("moveField(uint256)") + w(idx); exp = ref_move(ref, idx)
        ok, out = call(evm, g, data)
        if ok != (exp is not None):
            return f"DIVERGENCE {name} step {step}: idx={idx} contract_accepts={ok} reference_accepts={exp is not None} board={ref}"
        if exp is not None: ref = exp; stats["ok"]+=1
        else: stats["rej"]+=1
        if step % 50 == 0 or exp is not None and step < 200:
            b = read_board(evm, g, name)
            if b != ref: return f"DIVERGENCE {name} step {step}: board contract={b} reference={ref}"
        if invariant(ref) != inv0: return f"PARITY CHANGED {name} step {step}"
        if solved(evm, g): return f"SOLVED?! {name} step {step} board={ref}"
    b = read_board(evm, g, name)
    if b != ref: return f"DIVERGENCE {name} final board contract={b} ref={ref}"
    return f"clean {name}: {n} calls, accepted={stats['ok']} rejected={stats['rej']}"

def controls(name):
    """positive controls: the harness must be able to see a win and a rejection"""
    evm, g = setup(name, ONE_MOVE)
    if solved(evm, g): return f"CONTROL FAIL {name}: ONE_MOVE reported solved before move"
    twod = name == "Game2D"
    data = sel("moveField(uint256,uint256)") + w(3) + w(3) if twod else sel("moveField(uint256)") + w(15)
    ok,_ = call(evm, g, data)
    if not ok or not solved(evm, g): return f"CONTROL FAIL {name}: ONE_MOVE + move 15 did not solve (ok={ok})"
    evm, g = setup(name, UNSOLVABLE)
    bad = sel("moveField(uint256,uint256)") + w(0) + w(0) if twod else sel("moveField(uint256)") + w(0)
    ok,_ = call(evm, g, bad)
    if ok: return f"CONTROL FAIL {name}: non-adjacent move accepted"
    return f"control ok {name}"

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    for nm in GAMES: print(controls(nm), flush=True)
    for nm in GAMES: print(run(nm, n, seed), flush=True)

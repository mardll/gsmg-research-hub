"""Registry + Game2D/Game flow, differential against a Python model of the published lock rules."""
import random, sys
from pyrevm import EVM, BlockEnv
from diff import sel, w, pack, code, UNSOLVABLE, ref_move, invariant
ADMIN="0x"+"aa"*20
USERS=["0x"+("%02x"%i)*20 for i in (0xb1,0xb2,0xb3)]
DEPOSIT=10**16; PRIZE=25*10**16; PERIOD=100

def adr(a): return w(int(a,16))
def call(evm, frm, to, data, value=0, gas=3_000_000):
    try: return True, bytes(evm.message_call(frm, to, calldata=data, value=value, gas=gas))
    except Exception as e: return False, str(e)

def setup(seed):
    evm=EVM(); evm.set_block_env(BlockEnv(number=1000))
    for a in [ADMIN]+USERS: evm.set_balance(a, 10**22)
    reg=evm.deploy(ADMIN, code("BountyRegistry")+adr(ADMIN)+w(DEPOSIT), value=10**18)
    games=[]
    for nm,arg in (("Game",1),("GameBitboard",1)):
        g=evm.deploy(ADMIN, code(nm)+adr(reg)+w(pack(UNSOLVABLE)))
        ok,_=call(evm,ADMIN,reg,sel("registerChallenge(address,uint128)")+adr(g)+w(PRIZE)); assert ok
        games.append((nm,g))
    return evm,reg,games

def run(n, seed):
    rnd=random.Random(seed); evm,reg,games=setup(seed)
    block=1000
    lock={g:(None,0) for _,g in games}      # model: claimer, valid_until
    boards={g:UNSOLVABLE[:] for _,g in games}
    for step in range(n):
        if rnd.random()<0.3:
            block+=rnd.choice([1,1,5,50,99,100,101,150]); evm.set_block_env(BlockEnv(number=block))
        nm,g=rnd.choice(games); u=rnd.choice(USERS); act=rnd.random()
        if act<0.25:   # lock
            dep=rnd.choice([DEPOSIT,DEPOSIT,DEPOSIT-1,2*DEPOSIT,0])
            ok,_=call(evm,u,reg,sel("lock(address)")+adr(g),value=dep)
            exp = dep>=DEPOSIT and not (lock[g][1]>block)
            if ok!=exp: return f"DIVERGE lock step{step} ok={ok} exp={exp} dep={dep} block={block} lock={lock[g]}"
            if ok: lock[g]=(u,block+PERIOD)
        elif act<0.75: # move
            idx=rnd.choice([i for i in range(16) if ref_move(boards[g],i)]+list(range(16))+[16,2**256-1])
            ok,_=call(evm,u,g,sel("moveField(uint256)")+w(idx))
            holds = lock[g][0]==u and lock[g][1]>block
            new=ref_move(boards[g],idx) if holds else None
            if ok!=(new is not None): return f"DIVERGE move step{step} ok={ok} exp={new is not None} holds={holds} idx={idx} block={block}"
            if ok: boards[g]=new
        elif act<0.9:  # claim (can never succeed: board is unsolvable)
            ok,_=call(evm,u,reg,sel("claim(address)")+adr(g))
            if ok: return f"CLAIM SUCCEEDED step{step} {nm} board={boards[g]}"
        else:          # isLocked / withdraw by non-admin
            ok,out=call(evm,u,reg,sel("isLocked(address)")+adr(g))
            exp=lock[g][1]>block
            if not ok or (int.from_bytes(out,'big')==1)!=exp: return f"DIVERGE isLocked step{step} got={out} exp={exp}"
            ok,_=call(evm,u,reg,sel("withdraw()"))
            if ok: return f"NON-ADMIN WITHDRAW OK step{step}"
    bal=evm.get_balance(reg)
    return f"clean registry flow: {n} steps, final registry balance {bal/1e18:.3f} ETH, parity {[invariant(b) for b in boards.values()]}"

if __name__=="__main__":
    for s in range(int(sys.argv[2]) if len(sys.argv)>2 else 3): print(run(int(sys.argv[1]), 100+s), flush=True)

#!/usr/bin/env python3
"""Bounded paragraph-edge and Today/I clue sweep for Aoi RBB."""
import hashlib, itertools, re, sys, time, os
from coincurve import PrivateKey
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import btc
def _pub(k):
    x,y=PrivateKey(k.to_bytes(32,"big")).public_key.point()
    return (x,y)
btc.pubkey=_pub
TARGET="14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W"
H=0x80000000
BLOCK44_WIF="KzGXbUuHWqjgz2fo22ti5dy35Lz126UdXeurijEf7WDWGLqXAeif"
TOMI="good solution"
PARAS = [
"And by the way, the FF and WW has meaning as well, as a dedication message. WW obviously is UUUU or \"four U, for you\". I leave it as an exercise for the reader to figure out who FF is.",
"The first four and last four words of the paragraph hinting at the solution.",
"Today, Satoshi's real identity",
"I recognize the signs.",
"Take the first words of that together and you get \"Today, I\". Like, \"today I come out as Satoshi\".",
"Take the next three words together and you get \"Satoshi's real identity, recognize the signs\". Like, \"if you want to know Satoshi's real identity, recognize the signs (at the end of the relevant paragraphs)."
]
FFWW_PARAS = [
"For those who don't know me, I'm Hal Finney. I got my start in crypto working on an early version of PGP, working closely with Phil Zimmermann. When Phil decided to start PGP Corporation, I was one of the first hires. I would work on PGP until my retirement. At the same time, I got involved with the Cypherpunks. I ran the first cryptographically based anonymous remailer, among other activities.",
"Fast forward to late 2008 and the announcement of Bitcoin. I've noticed that cryptographic graybeards (I was in my mid 50's) tend to get cynical. I was more idealistic; I have always loved crypto, the mystery and the paradox of it.",
"When Satoshi announced Bitcoin on the cryptography mailing list, he got a skeptical reception at best. Cryptographers have seen too many grand schemes by clueless noobs. They tend to have a knee jerk reaction.",
"When Satoshi announced the first release of the software, I grabbed it right away. I think I was the first person besides Satoshi to run bitcoin. I mined block 70-something, and I was the recipient of the first bitcoin transaction, when Satoshi sent ten coins to me as a test. I carried on an email conversation with Satoshi over the next few days, mostly me reporting bugs and him fixing them."
]
SEPS=("", " ", "\n", "\r\n", "\r\n\r\n")
def words(s):
    return re.findall(r"[A-Za-z0-9]+(?:['’][A-Za-z0-9]+)*",s)
def b58decode(s):
    alpha="123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"; n=0
    for c in s: n=n*58+alpha.index(c)
    raw=n.to_bytes((n.bit_length()+7)//8,"big") if n else b""
    return b"\0"*(len(s)-len(s.lstrip("1")))+raw
def keyforms():
    raw=b58decode(BLOCK44_WIF)
    assert len(raw)==38 and raw[0]==0x80 and raw[-5]==1 and raw[-4:]==hashlib.sha256(hashlib.sha256(raw[:-4]).digest()).digest()[:4], (len(raw),raw.hex())
    return (BLOCK44_WIF,raw[1:-5].hex())
def address(d,ix):
    m=btc.entropy_to_mnemonic(bytes.fromhex(d))
    seed=btc.mnemonic_seed(m,"")
    k=btc.derive_path(seed,(44+H,H,H,0,ix))
    return btc.p2pkh(_pub(k))
def maybe(x):
    if x is not None: yield x
def build():
    seen=set()
    def add(s):
        s=s.strip()
        if s and s not in seen:
            seen.add(s); return s
    edge=[]
    for p in PARAS + FFWW_PARAS:
        w=words(p)
        if len(w)>=4: edge.append((" ".join(w[:4])," ".join(w[-4:])))
    for first,last in edge:
        for a,b in ((first,last),(last,first)):
            for sep in SEPS: yield from maybe(add(a+sep+b))
    for (first,_),(_,last) in itertools.product(edge,edge):
        for a,b in ((first,last),(last,first)):
            for sep in SEPS: yield from maybe(add(a+sep+b))
    explicit=["Today, I","Satoshi's real identity, recognize the signs",
      "Today, I Satoshi's real identity, recognize the signs",
      "Today Satoshi's real identity I recognize the signs",
      "Today, Satoshi's real identity I recognize the signs"]
    for s in explicit:
        for variant in (s,s.lower(),s.upper()):
            if add(variant): yield variant
    forms=keyforms()
    bases=list(seen)
    for base in bases:
        for sep in SEPS:
            for key in forms:
                for link in (key,key[::-1]):
                    for body in (base+sep+link,link+sep+base,
                      base+sep+TOMI+sep+link,link+sep+TOMI+sep+base,
                      base+sep+link+sep+TOMI):
                        if add(body): yield body
def main():
    assert btc.addr_from_md5hex("9dd2efb9bc976c2095bd534d7b8d431c")=="19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN"
    assert btc.wif_from_md5hex("2941774a2abec9f30c7d6777d1d53d91",(44+H,H,H,0,1))=="L5Z66qPmUkTAsWQywjRNHDxHrX6J1X1SQedp6V8QsbaXR7rGd6ex"
    assert btc.addr_from_text("EMERGENCY TOMI climate EMERGENCY")=="13Cv6SXUnzGDT8JHqzzJ8xMPtsSdhJA4wd"
    print("PREFLIGHT PASS: Stage One, published index-1 WIF, Block76",flush=True)
    print("SOURCES: visible paragraphs 241-246 and four FF/WW sign-bearing paragraphs 231,232,233,235; first/last four words; cross-pairings; explicit Today/I; Block44 WIF/rawhex; TOMI",flush=True)
    t=time.time(); docs=0; hits=[]
    for body in build():
        d=hashlib.md5(body.encode("utf-8")).hexdigest(); docs+=1
        for ix in range(6):
            if address(d,ix)==TARGET:
                hits.append((ix,d,body))
                with open("AOI_PARAGRAPH_EDGE_HIT.txt","w",encoding="utf-8",newline="") as f:
                    f.write("index=%d\nmd5=%s\n"%(ix,d)); f.write(body)
                print("HIT index=%d md5=%s body=%r"%(ix,d,body),flush=True)
        if docs%1000==0: print("progress docs=%d rate=%.1f/s hits=%d"%(docs,docs/(time.time()-t),len(hits)),flush=True)
    print("DONE docs=%d derivations=%d hits=%d seconds=%.1f"%(docs,docs*6,len(hits),time.time()-t),flush=True)
    if not hits: print("NEGATIVE COMPLETE: bounded paragraph-edge/Today-I hypothesis only",flush=True)
if __name__=="__main__": main()

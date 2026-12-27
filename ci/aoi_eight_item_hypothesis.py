#!/usr/bin/env python3
"""Bounded Aoi RBB eight-item hypothesis sweep."""
import hashlib, itertools, os, sys, time
from coincurve import PrivateKey
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import btc
def _pub(k):
    x, y = PrivateKey(k.to_bytes(32, "big")).public_key.point()
    return (x, y)
btc.pubkey = _pub
TARGET = "14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W"
H = 0x80000000
BLOCK44_WIF = "KzGXbUuHWqjgz2fo22ti5dy35Lz126UdXeurijEf7WDWGLqXAeif"
TOMI = "good solution"
HEAD = ("For", "Fast", "When", "When")
TAIL = ("activities", "it", "reaction", "them")
SEPS = ("", " ", "\n", "\r\n", "\r\n\r\n")
def b58decode(s):
    alphabet = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    n = 0
    for c in s: n = n * 58 + alphabet.index(c)
    raw = n.to_bytes((n.bit_length()+7)//8, "big") if n else b""
    return b"\0" * (len(s)-len(s.lstrip("1"))) + raw
def atbash(s):
    out=[]
    for c in s:
        if "a" <= c <= "z": out.append(chr(ord("z")-(ord(c)-ord("a"))))
        elif "A" <= c <= "Z": out.append(chr(ord("Z")-(ord(c)-ord("A"))))
        else: out.append(c)
    return "".join(out)
def key_forms():
    raw=b58decode(BLOCK44_WIF)
    assert len(raw)==38 and raw[0]==0x80 and raw[-5]==1 and raw[-4:]==hashlib.sha256(hashlib.sha256(raw[:-4]).digest()).digest()[:4], (len(raw),raw.hex()), (len(raw),raw.hex())
    payload=raw[1:-5]
    assert len(payload)==32
    return (("wif",BLOCK44_WIF),("hex",payload.hex()))
def address_for_digest(digest,index):
    mnemonic=btc.entropy_to_mnemonic(bytes.fromhex(digest))
    seed=btc.mnemonic_seed(mnemonic,"")
    key=btc.derive_path(seed,(44+H,H,H,0,index))
    return btc.p2pkh(_pub(key))
def build_cores():
    seen=set()
    for left,right in ((HEAD,TAIL),(TAIL,HEAD)):
        for lp in itertools.permutations(left):
            for rp in itertools.permutations(right):
                for lc in itertools.combinations(range(4),2):
                    lset=set(lc)
                    lwords=tuple(atbash(w) if i in lset else w for i,w in enumerate(lp))
                    for rc in itertools.combinations(range(4),2):
                        rset=set(rc)
                        rwords=tuple(atbash(w) if i in rset else w for i,w in enumerate(rp))
                        phrase=" ".join(lwords+rwords)
                        if phrase not in seen:
                            seen.add(phrase)
                            yield phrase
def candidates():
    seen=set()
    forms=key_forms()
    for core in build_cores():
        if core not in seen:
            seen.add(core); yield core
        for sep in SEPS:
            for kind,key in forms:
                for link in (key,key[::-1]):
                    body=core+sep+link
                    if body not in seen:
                        seen.add(body); yield body
                    for tomi_first in (False,True):
                        if tomi_first: body=core+sep+TOMI+sep+link
                        else: body=core+sep+link+sep+TOMI
                        if body not in seen:
                            seen.add(body); yield body
def main():
    a=btc.addr_from_md5hex("9dd2efb9bc976c2095bd534d7b8d431c")
    assert a=="19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN",a
    w=btc.wif_from_md5hex("2941774a2abec9f30c7d6777d1d53d91",(44+H,H,H,0,1))
    assert w=="L5Z66qPmUkTAsWQywjRNHDxHrX6J1X1SQedp6V8QsbaXR7rGd6ex",w
    assert btc.addr_from_text("EMERGENCY TOMI climate EMERGENCY")=="13Cv6SXUnzGDT8JHqzzJ8xMPtsSdhJA4wd"
    print("PREFLIGHT PASS: Stage-One address, published index-1 WIF, Block76 address, Block44 WIF decode",flush=True)
    print("HEAD=%r TAIL=%r; exactly 2/4 Atbash per group; Block44 link=WIF/rawhex" %(HEAD,TAIL),flush=True)
    t0=time.time(); docs=0; hits=[]
    for body in candidates():
        d=hashlib.md5(body.encode("utf-8")).hexdigest(); docs+=1
        for ix in range(6):
            if address_for_digest(d,ix)==TARGET:
                hits.append((ix,d,body))
                with open("AOI_EIGHT_ITEM_HIT.txt","w",encoding="utf-8",newline="") as f:
                    f.write("index=%d\nmd5=%s\n"%(ix,d)); f.write(body)
                print("HIT index=%d md5=%s body=%r"%(ix,d,body),flush=True)
        if docs%5000==0: print("progress docs=%d rate=%.1f/s hits=%d"%(docs,docs/(time.time()-t0),len(hits)),flush=True)
    print("DONE docs=%d derivations=%d hits=%d seconds=%.1f"%(docs,docs*6,len(hits),time.time()-t0),flush=True)
    if not hits: print("NEGATIVE COMPLETE for this bounded eight-item interpretation only",flush=True)
if __name__=="__main__": main()

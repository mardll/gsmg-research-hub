#!/usr/bin/env python3
"""Bounded 44-residue sign-set sweep for Aoi RBB.

Tests every paragraph-index residue class modulo 44 and its complement,
under four edge mutation modes, both paragraph joins, and BIP44 indices 0..5.
This is a semantic paragraph-selector experiment, not a byte-offset sweep.
"""
import hashlib, os, re, sys, time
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

def alpha_positions(s):
    return [i for i, c in enumerate(s) if c.isalpha()]

def mutate(p, mode):
    pos = alpha_positions(p)
    if not pos:
        return p
    q = list(p)
    if mode in ("both_para", "head_only", "s1"):
        q[pos[0]] = q[pos[0]].lower()
    if mode == "both_para":
        q[pos[-1]] = q[pos[-1]].upper()
    elif mode == "tail_only":
        q[pos[-1]] = q[pos[-1]].upper()
    elif mode == "s1":
        m = re.search(r"[.!?](?=\\s|$)", p)
        seg = p[:m.end()] if m else p
        sp = alpha_positions(seg)
        if sp:
            q[sp[-1]] = q[sp[-1]].upper()
    return "".join(q)

def address(md5hex, index):
    ent = bytes.fromhex(md5hex)
    mnemonic = btc.entropy_to_mnemonic(ent)
    seed = btc.mnemonic_seed(mnemonic, "")
    key = btc.derive_path(seed, (44 + H, H, H, 0, index))
    return btc.p2pkh(_pub(key))

def load():
    path = os.path.join(HERE, "base_chapter_lf.txt")
    p = open(path, encoding="utf-8").read().split("\\n\\n")
    assert len(p) == 273, len(p)
    assert sum(map(len, p)) + 2 * (len(p)-1) == 45450
    assert hashlib.md5("\\n\\n".join(p).encode()).hexdigest() == "46a308c279540a33e977ea1f660e8458"
    assert hashlib.md5("\\r\\n\\r\\n".join(p).encode()).hexdigest() == "bd07e6ee209c5ab65d874bbbcfccda18"
    return p

def main():
    # Independent pipeline preflight: author's published index-1 WIF and Block76 address.
    wif = btc.wif_from_md5hex("2941774a2abec9f30c7d6777d1d53d91",
        (44 + H, H, H, 0, 1))
    assert wif == "L5Z66qPmUkTAsWQywjRNHDxHrX6J1X1SQedp6V8QsbaXR7rGd6ex", wif
    b76 = btc.addr_from_md5hex(hashlib.md5(b"EMERGENCY TOMI climate EMERGENCY").hexdigest())
    assert b76 == "13Cv6SXUnzGDT8JHqzzJ8xMPtsSdhJA4wd", b76
    P = load()
    modes = ("both_para", "head_only", "tail_only", "s1")
    joins = (("\\r\\n\\r\\n", "CRLF2"), ("\\n\\n", "LF2"))
    hits, texts, derivations = [], 0, 0
    t0 = time.time()
    for residue in range(44):
        selected = {i for i in range(273) if (i + 1) % 44 == residue}
        assert selected
        for polarity in ("class", "complement"):
            chosen = selected if polarity == "class" else set(range(273)) - selected
            for mode in modes:
                Q = [mutate(p, mode) if i in chosen else p for i, p in enumerate(P)]
                for sep, join_name in joins:
                    body = sep.join(Q)
                    digest = hashlib.md5(body.encode("utf-8")).hexdigest()
                    texts += 1
                    for ix in range(6):
                        derivations += 1
                        a = address(digest, ix)
                        if a == TARGET:
                            item = (residue, polarity, mode, join_name, ix, digest)
                            hits.append(item)
                            out = os.path.join(HERE, "HIT_44_LATTICE.txt")
                            with open(out, "w", encoding="utf-8", newline="") as f:
                                f.write(repr(item) + "\\n")
                                f.write(body)
                            print("HIT", item, flush=True)
    assert texts == 44 * 2 * 4 * 2, texts
    assert derivations == texts * 6, derivations
    print("PREFLIGHT PASS: published vector + Block76 + 273-paragraph base + both certified digests", flush=True)
    print("DONE texts=%d derivations=%d hits=%d seconds=%.1f" %
          (texts, derivations, len(hits), time.time()-t0), flush=True)
    if not hits:
        print("NEGATIVE COMPLETE: all 44 residues x both polarities x 4 modes x 2 joins x indices 0..5", flush=True)

if __name__ == "__main__":
    main()

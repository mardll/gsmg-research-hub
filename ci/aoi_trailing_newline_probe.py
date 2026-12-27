#!/usr/bin/env python3
"""Targeted probe for terminal newline bytes omitted by earlier RBB sweeps.

Tests paragraph-edge masks at BIP44 indices 0..5 with both confirmed joins and
terminal LF/CRLF. Includes baseline, every single VIOL axis, each FFWW replica
group and combinations of those groups, and the all-axis mask.
"""
import hashlib
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import btc

TARGET = "14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W"
VIOL = [4, 5, 6, 7, 92, 93, 94, 95, 167, 168, 169, 170,
        230, 231, 232, 234, 235, 69, 99, 101, 105, 119, 131, 138, 258]
H = btc.H

def flip(p):
    a = [i for i, c in enumerate(p) if c.isalpha()]
    if not a:
        return p
    c = list(p)
    c[a[0]] = c[a[0]].lower()
    c[a[-1]] = c[a[-1]].upper()
    return "".join(c)

def masks():
    out = {0, (1 << len(VIOL)) - 1}
    for i in range(len(VIOL)):
        out.add(1 << i)
    # Four four-paragraph replica groups, in all non-empty combinations.
    groups = [0xF << (4 * i) for i in range(4)]
    for combo in range(1, 1 << 4):
        m = 0
        for i, g in enumerate(groups):
            if (combo >> i) & 1:
                m |= g
        out.add(m)
    return sorted(out)

def main():
    path = Path(__file__).resolve().parent / "base_chapter_lf.txt"
    P = path.read_text(encoding="utf-8").split("\n\n")
    assert len(P) == 273, len(P)
    assert sum(map(len, P)) + 2 * (len(P) - 1) == 45450
    assert sum(p.count("\n") for p in P) == 10, "expected 10 internal <br> breaks"
    assert sum(len(line) - len(line.rstrip(" ")) for p in P for line in p.split("\n")) == 17, "trailing-space census changed"
    assert sum(p.count("\u00a0") for p in P) == 6, "NBSP characters were lost"
    base_lf = "\n\n".join(P)
    assert hashlib.md5(base_lf.encode("utf-8")).hexdigest() == "46a308c279540a33e977ea1f660e8458"
    browser_copy = ["\n".join(line.rstrip(" ") for line in p.split("\n")) for p in P]
    browser_lf = "\n\n".join(browser_copy)
    assert sum(len(a) - len(b) for p, q in zip(P, browser_copy) for a, b in zip(p.split("\n"), q.split("\n"))) == 17
    browser_md5 = hashlib.md5(browser_lf.encode("utf-8")).hexdigest()
    assert browser_md5 == "a860dc85fa5b5b89a2ba403213e1752c", browser_md5
    assert btc.addr_from_md5hex("9dd2efb9bc976c2095bd534d7b8d431c",
                                (44 + H, H, H, 0, 0)) == "19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN"
    assert btc.addr_from_text("EMERGENCY TOMI climate EMERGENCY") == "13Cv6SXUnzGDT8JHqzzJ8xMPtsSdhJA4wd"
    print("PRECHECK PASS: 273 paragraphs; 10 internal breaks; 17 trailing spaces; 6 NBSP; stored and browser-copy MD5s certified")
    flip_map = {i: flip(p) for i, p in enumerate(P)}
    copy_flip_map = {i: flip(p) for i, p in enumerate(browser_copy)}
    candidates = masks()
    print("MASKS", len(candidates), "axes", len(VIOL), "indices 0..5")
    hits = 0
    variants = [
        ("LFLF_LFBR", b"\n\n", "\n"),
        ("CRLFCRLF_LFBR", b"\r\n\r\n", "\n"),
        ("CRLFCRLF_CRLFBR", b"\r\n\r\n", "\r\n"),
    ]
    suffixes = [("NONE", b""), ("LF", b"\n"), ("CRLF", b"\r\n")]
    space_modes = [("STORED", P, flip_map), ("BROWSER_COPY_TRIM", browser_copy, copy_flip_map)]
    total = len(space_modes) * len(variants) * len(suffixes) * len(candidates) * 6
    print("PLAN", total, "derivations: stored/browser-copy whitespace x 3 serializations x 3 suffixes x masks x 6 indices")
    for space_name, paragraphs, flips in space_modes:
        for variant_name, sep, inner in variants:
            for suffix_name, suffix in suffixes:
                for mask in candidates:
                    selected = {VIOL[i] for i in range(len(VIOL)) if (mask >> i) & 1}
                    parts = []
                    for i in range(273):
                        p = flips[i] if i in selected else paragraphs[i]
                        if inner != "\n":
                            p = p.replace("\n", inner)
                        parts.append(p.encode("utf-8"))
                    text = sep.join(parts) + suffix
                    digest = hashlib.md5(text).hexdigest()
                    for ix in range(6):
                        addr = btc.addr_from_md5hex(digest, (44 + H, H, H, 0, ix))
                        if addr == TARGET:
                            hits += 1
                            name = f"HIT_{space_name}_{variant_name}_{suffix_name}_{mask}_{ix}.bin"
                            Path(name).write_bytes(text)
                            print("*** HIT", name, "md5", digest, "address", addr, flush=True)
                print("DONE", space_name, variant_name, "terminal", suffix_name,
                      "masks", len(candidates), "hits_so_far", hits, flush=True)
    print("FINAL hits", hits, "of", total, "derivations", flush=True)

if __name__ == "__main__":
    main()

# Workflow trigger commit: execute this targeted probe after the workflow definition is present.

# Trigger workflow after the probe and workflow file were committed together.

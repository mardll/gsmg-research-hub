#!/usr/bin/env python3
"""Per-paragraph first-occurrence identity probe for Aoi RBB.

This tests a new, clue-grounded interpretation of "the ends of the relevant
paragraphs": each selected paragraph is its own text scope, and in each scope
the first occurrence of each identity letter is uppercased.

Paragraph selectors:
- outside THOASIM: paragraphs whose initials are not in the sign-letter class
  derived from the Satoshi/Thomas anagram and described in the chapter;
- FFWW: the three maximal authored contiguous quartets;
- all chapter and Satoshi Code are comparison controls.

Identity strings preserve multiplicity. Stage-One paragraph-edge operations
are tested as a separate combined mode, not silently fused into the base rule.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE))
import btc

CHAPTER=ROOT/"ci"/"base_chapter_lf.txt"
LIVE="14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W"
OLD="1EFojcAo2vbhRGCGCa7q8Wwvzss28mhQYC"
STAGE1_MD5="9dd2efb9bc976c2095bd534d7b8d431c"
STAGE1_ADDR="19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN"
BASES={
 b"\n\n":"46a308c279540a33e977ea1f660e8458",
 b"\r\n\r\n":"bd07e6ee209c5ab65d874bbbcfccda18"
}
IDENTITIES=("HALFINNEY","THOMAS","SATOSHI","HAROLDTHOMASFINNEY")
SIGN=set("THOASIM")
QUADS=((5,6,7,8),(93,94,95,96),(168,169,170,171))


def para_initial(p:str)->str:
    return next((c.upper() for c in p if c.isalpha()),"?")

def para_last_alpha(p:str)->str:
    return next((c.upper() for c in reversed(p) if c.isalpha()),"?")

def edge_flip(p:str)->str:
    alpha=[i for i,c in enumerate(p) if c.isalpha()]
    if not alpha: return p
    chars=list(p)
    chars[alpha[0]]=chars[alpha[0]].lower()
    chars[alpha[-1]]=chars[alpha[-1]].upper()
    return "".join(chars)

def per_para_first_occurrence(paragraphs:list[str],selected:list[int],identity:str):
    required=Counter(ch for ch in identity if ch.isalpha())
    out=list(paragraphs)
    positions=[]
    for pno in selected:
        p=out[pno-1]
        found=Counter()
        chars=list(p)
        for offset,ch in enumerate(p):
            u=ch.upper()
            if u in required and found[u]<required[u]:
                found[u]+=1
                if ch.islower():
                    chars[offset]=ch.upper()
                    positions.append({"paragraph":pno,"offset_0based":offset,"letter":u,"original":ch})
                if found==required:
                    break
        out[pno-1]="".join(chars)
    return out,positions

def selected_sets(paragraphs:list[str]):
    allp=list(range(1,len(paragraphs)+1))
    code=list(range(175,247))
    nonsign=[i for i,p in enumerate(paragraphs,1) if para_initial(p) not in SIGN]
    fw=[i for i,p in enumerate(paragraphs,1) if para_initial(p) in {"F","W"}]
    quads=[i for q in QUADS for i in q]
    return {
      "all_chapter":allp,
      "satoshi_code":code,
      "non_THOASIM_paragraphs":nonsign,
      "F_or_W_initial_paragraphs":fw,
      "three_authored_FFWW_quartets":quads
    }

def main()->int:
    # Calibrate the selector operation exactly on the two known examples.
    b2="I posted A similar message to the Basecamp, but had to also come visit you all here on Reddit."
    p2,ps2=per_para_first_occurrence([b2],[1],"YANG")
    assert p2[0]=="I posted A similar messaGe to the Basecamp, but had to also come visit You all here oN Reddit."
    b29="A pleasant female voice."
    p29,ps29=per_para_first_occurrence([b29],[1],"AOI")
    assert p29[0]=="A pleasant female vOIce."

    raw=CHAPTER.read_text(encoding="utf-8")
    assert "\r" not in raw
    paragraphs=raw.split("\n\n")
    assert len(paragraphs)==273
    assert sum(map(len,paragraphs))+2*(len(paragraphs)-1)==45450
    for sep,want in BASES.items():
        got=hashlib.md5(sep.join(p.encode("utf-8") for p in paragraphs)).hexdigest()
        assert got==want,(repr(sep),got,want)
    assert btc.addr_from_md5hex(STAGE1_MD5)==STAGE1_ADDR

    sets=selected_sets(paragraphs)
    results={
      "status":"PASS_NO_HIT",
      "source":"ci/base_chapter_lf.txt",
      "paragraph_count":len(paragraphs),
      "sign_class":"THOASIM",
      "selected_paragraph_counts":{k:len(v) for k,v in sets.items()},
      "identity_strings":list(IDENTITIES),
      "multiplicity":"preserved",
      "calibrations":{"Block2_YANG":"PASS","Block29_AOI":"PASS","StageOne":"PASS"},
      "base_md5":{"LFLF":BASES[b"\n\n"],"CRLFCRLF":BASES[b"\r\n\r\n"]},
      "targets":[LIVE,OLD],
      "indices":list(range(6)),
      "hypotheses":{},
      "hits":[]
    }
    outdir=ROOT/"aoi_rbb_per_paragraph_candidates"
    outdir.mkdir(exist_ok=True)
    for scope,selected in sets.items():
        for identity in IDENTITIES:
            transformed,positions=per_para_first_occurrence(paragraphs,selected,identity)
            for mode in ("per_para_first_only","per_para_first_plus_edge"):
                candidate=transformed
                if mode.endswith("plus_edge"):
                    candidate=list(transformed)
                    for pno in selected:
                        candidate[pno-1]=edge_flip(candidate[pno-1])
                key=f"{scope}__{identity.lower()}__{mode}"
                serials={}
                for jname,sep in (("CRLFCRLF",b"\r\n\r\n"),("LFLF",b"\n\n")):
                    body=sep.join(p.encode("utf-8") for p in candidate)
                    digest=hashlib.md5(body).hexdigest()
                    addresses={}
                    for index in range(6):
                        path=(44+btc.H,0+btc.H,0+btc.H,0,index)
                        address=btc.addr_from_md5hex(digest,path)
                        addresses[str(index)]=address
                        if address in (LIVE,OLD):
                            results["status"]="HIT_REQUIRES_INDEPENDENT_REPRODUCTION"
                            hit={"hypothesis":key,"join":jname,"index":index,"md5":digest,"address":address}
                            results["hits"].append(hit)
                            (outdir/f"{key}_{jname}_i{index}.bin").write_bytes(body)
                    serials[jname]={"bytes":len(body),"md5":digest,"addresses_by_index":addresses}
                results["hypotheses"][key]={
                    "scope":scope,
                    "selected_paragraphs":selected,
                    "selected_paragraph_count":len(selected),
                    "identity":identity,
                    "mode":mode,
                    "position_changes":len(positions)+(len(selected)*2 if mode.endswith("plus_edge") else 0),
                    "first_occurrence_positions":positions,
                    "serializations":serials
                }
    (ROOT/"aoi_rbb_per_paragraph_results.json").write_text(json.dumps(results,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(results,indent=2,sort_keys=True))
    return 0

if __name__=="__main__":
    raise SystemExit(main())

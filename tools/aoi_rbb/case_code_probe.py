#!/usr/bin/env python3
"""Clue-grounded first-occurrence case probe, calibrated on Blocks 2 and 29.

The operation is narrow: in the explicitly identified Satoshi Code section
(paragraphs 175-246), uppercase the first occurrence of each distinct letter
in a clue-derived identity string. A second family combines that operation
with the three authored FFWW/STNM paragraph-edge quartets.

This is not a general case-flip sweep. Each candidate is generated from an
immutable source string and carries a reviewable list of exact positions.
"""
from __future__ import annotations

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
IDENTITIES=("HALFINNEY","THOMAS","SATOSHI")
START_P=175
END_P=246
FFWW_GROUPS=((5,6,7,8),(93,94,95,96),(168,169,170,171))


def first_occurrence_positions(paragraphs:list[str],identity:str,start_p:int=START_P,end_p:int=END_P):
    wanted=set(identity.upper())
    found={}
    for pno in range(start_p,end_p+1):
        paragraph=paragraphs[pno-1]
        for offset,ch in enumerate(paragraph):
            u=ch.upper()
            if u in wanted and u.isalpha() and u not in found:
                found[u]=(pno,offset,ch)
                if len(found)==len(wanted):
                    break
        if len(found)==len(wanted):
            break
    return found


def upper_first_occurrences(paragraphs:list[str],identity:str,start_p:int=START_P,end_p:int=END_P):
    found=first_occurrence_positions(paragraphs,identity,start_p,end_p)
    out=list(paragraphs)
    for letter,(pno,offset,ch) in found.items():
        if ch.islower():
            chars=list(out[pno-1])
            chars[offset]=ch.upper()
            out[pno-1]="".join(chars)
    return out,found


def edge_flip(paragraph:str)->str:
    alpha=[i for i,ch in enumerate(paragraph) if ch.isalpha()]
    if not alpha:
        return paragraph
    chars=list(paragraph)
    chars[alpha[0]]=chars[alpha[0]].lower()
    chars[alpha[-1]]=chars[alpha[-1]].upper()
    return "".join(chars)


def combine_ffww_edges(paragraphs:list[str])->list[str]:
    out=list(paragraphs)
    selected={p for group in FFWW_GROUPS for p in group}
    for pno in selected:
        out[pno-1]=edge_flip(out[pno-1])
    return out


def md5_body(paragraphs:list[str],sep:bytes)->str:
    return hashlib.md5(sep.join(p.encode("utf-8") for p in paragraphs)).hexdigest()


def calibrate_known_examples():
    # Run-1 Block 2: first occurrence of each letter in surname YANG.
    block2="I posted A similar message to the Basecamp, but had to also come visit you all here on Reddit."
    b2=list(block2)
    seen=set()
    for i,ch in enumerate(block2):
        letter=ch.upper()
        if letter in set("YANG") and letter not in seen:
            b2[i]=ch.upper()
            seen.add(letter)
    assert "".join(b2)=="I posted A similar messaGe to the Basecamp, but had to also come visit You all here oN Reddit."
    assert seen==set("YANG")

    # Run-1 Block 29: the clue selects sentence 2; the first A/O/I encode AOI.
    block29="A pleasant female voice."
    b29,found=upper_first_occurrences([block29],"AOI",1,1)
    assert b29[0]=="A pleasant female vOIce."
    assert set(found)==set("AOI")
    return {"block2_YANG":"PASS","block29_AOI":"PASS"}


def main()->int:
    known_examples=calibrate_known_examples()
    raw=CHAPTER.read_text(encoding="utf-8")
    assert "\r" not in raw
    paragraphs=raw.split("\n\n")
    assert len(paragraphs)==273
    assert sum(map(len,paragraphs))+2*(len(paragraphs)-1)==45450

    for sep,want in BASES.items():
        got=hashlib.md5(sep.join(p.encode() for p in paragraphs)).hexdigest()
        assert got==want,(repr(sep),got,want)
    assert btc.addr_from_md5hex(STAGE1_MD5)==STAGE1_ADDR

    candidates={}
    for identity in IDENTITIES:
        transformed,positions=upper_first_occurrences(paragraphs,identity)
        candidates["first_occurrence_"+identity.lower()]={
            "identity":identity,
            "family":"first_occurrence_only",
            "paragraphs":transformed,
            "positions":{k:{"paragraph":v[0],"offset_0based":v[1],"original":v[2]} for k,v in positions.items()},
            "selected_in_text_order":"".join(sorted(positions,key=lambda k:(positions[k][0],positions[k][1])))
        }
        combined=combine_ffww_edges(transformed)
        candidates["ffww_edges_plus_"+identity.lower()]={
            "identity":identity,
            "family":"three_FFWW_STNM_groups_plus_first_occurrence",
            "paragraphs":combined,
            "positions":{k:{"paragraph":v[0],"offset_0based":v[1],"original":v[2]} for k,v in positions.items()},
            "selected_in_text_order":"".join(sorted(positions,key=lambda k:(positions[k][0],positions[k][1]))),
            "edge_paragraphs":[p for group in FFWW_GROUPS for p in group]
        }

    results={
      "status":"PASS_NO_HIT",
      "source":"ci/base_chapter_lf.txt",
      "paragraphs":len(paragraphs),
      "scope":{"start_paragraph":START_P,"end_paragraph":END_P,"section":"2. The Satoshi Code"},
      "identity_strings":list(IDENTITIES),
      "stage1_vector":{"md5":STAGE1_MD5,"address_index_0":STAGE1_ADDR,"status":"PASS"},
      "known_example_calibrations":known_examples,
      "base_md5":{"LFLF":BASES[b"\n\n"],"CRLFCRLF":BASES[b"\r\n\r\n"]},
      "targets":[LIVE,OLD],
      "indices":list(range(6)),
      "hypotheses":{},
      "hits":[]
    }
    outdir=ROOT/"aoi_rbb_case_code_candidates"
    outdir.mkdir(exist_ok=True)

    for name,item in candidates.items():
        pars=item.pop("paragraphs")
        serials={}
        for join_name,sep in (("CRLFCRLF",b"\r\n\r\n"),("LFLF",b"\n\n")):
            digest=md5_body(pars,sep)
            addresses={}
            for index in range(6):
                path=(44+btc.H,0+btc.H,0+btc.H,0,index)
                addresses[str(index)]=btc.addr_from_md5hex(digest,path)
                if addresses[str(index)] in (LIVE,OLD):
                    results["status"]="HIT_REQUIRES_INDEPENDENT_REPRODUCTION"
                    hit={"hypothesis":name,"join":join_name,"index":index,"md5":digest,"address":addresses[str(index)]}
                    results["hits"].append(hit)
                    (outdir/f"{name}_{join_name}_i{index}.bin").write_bytes(sep.join(p.encode() for p in pars))
            serials[join_name]={"bytes":len(sep.join(p.encode() for p in pars)),"md5":digest,"addresses_by_index":addresses}
        item["serializations"]=serials
        results["hypotheses"][name]=item

    (ROOT/"aoi_rbb_case_code_results.json").write_text(json.dumps(results,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(results,indent=2,sort_keys=True))
    return 0


if __name__=="__main__":
    raise SystemExit(main())

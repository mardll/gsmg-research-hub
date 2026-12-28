#!/usr/bin/env python3
"""Sentence-scope first-occurrence identity probe for Aoi RBB.

For every clue-selected paragraph, treat either its first or its last sentence
as an independent scope. Within that sentence, uppercase the first occurrence
of each character in an identity string, preserving repeated letters.

This directly tests the Block 2 / Block 29 operation against the RBB wording
"recognize the signs at the end of the relevant paragraphs", without a
free-form sentence sweep.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
import re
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
CLOSE='\"\'”’)]}'


def paragraph_initial(p:str)->str:
    return next((c.upper() for c in p if c.isalpha()),"?")

def split_sentence_spans(p:str):
    """Return exact [start,end) sentence spans using punctuation + whitespace.

    Periods in common abbreviations and ellipses are not treated as sentence
    boundaries. All original whitespace and punctuation remain in the source.
    """
    spans=[]
    start=0
    i=0
    abbreviations={"e.g.","i.e.","mr.","mrs.","ms.","dr.","prof.","vs.","etc.","st."}
    while i<len(p):
        if p[i] not in ".!?":
            i+=1
            continue
        if p[i]=="." and (i>0 and p[i-1]=="." or (i+1<len(p) and p[i+1]==".")):
            i+=1
            continue
        j=i+1
        while j<len(p) and p[j] in CLOSE:
            j+=1
        token_start=max(p.rfind(" ",start,i),p.rfind("\n",start,i),p.rfind("\t",start,i))+1
        token=p[token_start:i+1].lower()
        if p[i]=="." and token in abbreviations:
            i+=1
            continue
        if j==len(p):
            spans.append((start,j))
            start=j
            i=j
            continue
        if p[j].isspace():
            k=j
            while k<len(p) and p[k].isspace():
                k+=1
            if k<len(p):
                spans.append((start,j))
                start=k
                i=k
                continue
        i+=1
    if start<len(p) and p[start:].strip():
        spans.append((start,len(p)))
    if not spans and p:
        spans=[(0,len(p))]
    return spans


def select_scope_paragraphs(paragraphs:list[str]):
    allp=list(range(1,len(paragraphs)+1))
    non_sign=[i for i,p in enumerate(paragraphs,1) if paragraph_initial(p) not in SIGN]
    fw=[i for i,p in enumerate(paragraphs,1) if paragraph_initial(p) in {"F","W"}]
    quads=[i for q in QUADS for i in q]
    source_quote=[231,232,233,235]
    return {
      "all_chapter":allp,
      "satoshi_code":[175,246] and list(range(175,247)),
      "non_THOASIM_paragraphs":non_sign,
      "three_authored_FFWW_quartets":quads,
      "embedded_Finney_FFW_W_paragraphs":source_quote
    }


def apply_sentence_occurrences(paragraphs:list[str],selected:list[int],identity:str,which:str):
    required=Counter(ch for ch in identity if ch.isalpha())
    out=list(paragraphs)
    positions=[]
    sentence_counts={}
    for pno in selected:
        p=out[pno-1]
        spans=split_sentence_spans(p)
        if not spans:
            continue
        start,end=spans[0] if which=="first_sentence" else spans[-1]
        sentence_counts[str(pno)]=len(spans)
        chars=list(p)
        found=Counter()
        for offset in range(start,end):
            ch=p[offset]
            u=ch.upper()
            if u in required and found[u]<required[u]:
                found[u]+=1
                if ch.islower():
                    chars[offset]=ch.upper()
                    positions.append({
                      "paragraph":pno,
                      "sentence_selector":which,
                      "sentence_count_in_paragraph":len(spans),
                      "sentence_start":start,
                      "sentence_end":end,
                      "offset_0based":offset,
                      "letter":u,
                      "original":ch
                    })
                if found==required:
                    break
        out[pno-1]="".join(chars)
    return out,positions,sentence_counts


def apply_edge_flip(p:str)->str:
    alpha=[i for i,c in enumerate(p) if c.isalpha()]
    if not alpha:return p
    chars=list(p)
    chars[alpha[0]]=chars[alpha[0]].lower()
    chars[alpha[-1]]=chars[alpha[-1]].upper()
    return "".join(chars)


def main()->int:
    # Calibrate the sentence-scope rule with the two known first-run solutions.
    b2="I posted A similar message to the Basecamp, but had to also come visit you all here on Reddit."
    b2s,_,_=apply_sentence_occurrences([b2],[1],"YANG","first_sentence")
    assert b2s[0]=="I posted A similar messaGe to the Basecamp, but had to also come visit You all here oN Reddit."
    b29="A pleasant female voice."
    b29s,_,_=apply_sentence_occurrences([b29],[1],"AOI","last_sentence")
    assert b29s[0]=="A pleasant female vOIce."

    raw=CHAPTER.read_text(encoding="utf-8")
    assert "\r" not in raw
    paragraphs=raw.split("\n\n")
    assert len(paragraphs)==273
    assert sum(map(len,paragraphs))+2*(len(paragraphs)-1)==45450
    for sep,want in BASES.items():
        got=hashlib.md5(sep.join(p.encode("utf-8") for p in paragraphs)).hexdigest()
        assert got==want,(repr(sep),got,want)
    assert btc.addr_from_md5hex(STAGE1_MD5)==STAGE1_ADDR

    scopes=select_scope_paragraphs(paragraphs)
    results={
      "status":"PASS_NO_HIT",
      "source":"ci/base_chapter_lf.txt",
      "paragraph_count":len(paragraphs),
      "sign_class":"THOASIM",
      "scope_paragraph_counts":{k:len(v) for k,v in scopes.items()},
      "identity_strings":list(IDENTITIES),
      "sentence_selectors":["first_sentence","last_sentence"],
      "modes":["sentence_first_occurrence_only","same_plus_stage1_edge_flip_on_selected_paragraphs"],
      "known_example_calibrations":{"Block2_YANG":"PASS","Block29_AOI":"PASS","StageOne":"PASS"},
      "base_md5":{"LFLF":BASES[b"\n\n"],"CRLFCRLF":BASES[b"\r\n\r\n"]},
      "targets":[LIVE,OLD],
      "indices":list(range(6)),
      "hypotheses":{},
      "hits":[]
    }
    outdir=ROOT/"aoi_rbb_per_sentence_candidates"
    outdir.mkdir(exist_ok=True)
    for scope,selected in scopes.items():
      for identity in IDENTITIES:
       for which in ("first_sentence","last_sentence"):
        transformed,positions,sentence_counts=apply_sentence_occurrences(paragraphs,selected,identity,which)
        for mode in ("sentence_first_occurrence_only","sentence_first_plus_edge"):
          candidate=list(transformed)
          if mode.endswith("plus_edge"):
           for pno in selected:
            candidate[pno-1]=apply_edge_flip(candidate[pno-1])
          key=f"{scope}__{identity.lower()}__{which}__{mode}"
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
           "identity":identity,
           "sentence_selector":which,
           "mode":mode,
           "sentence_counts":sentence_counts,
           "position_changes":len(positions)+(len(selected)*2 if mode.endswith("plus_edge") else 0),
           "first_occurrence_positions":positions,
           "serializations":serials
          }
    (ROOT/"aoi_rbb_per_sentence_results.json").write_text(json.dumps(results,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(results,indent=2,sort_keys=True))
    return 0

if __name__=="__main__":
    raise SystemExit(main())

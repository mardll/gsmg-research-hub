#!/usr/bin/env python3
"""Last-word / last-four-words first-occurrence probe for Aoi RBB.

Rationale: the chapter explicitly says to recognize signs at the ends of the
relevant paragraphs and separately emphasizes the first/last four words of a
hinting paragraph. This is a narrow lexical-boundary experiment: within each
clue-selected paragraph, use either its final word or its final four words as
an independent scope and uppercase the first occurrence of each letter in a
clue-derived identity string.

Selectors and identities are explicit; no arbitrary wordlist generation.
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
WORD_RE=re.compile(r"[A-Za-z0-9]+(?:['’][A-Za-z0-9]+)*")


def paragraph_initial(p:str)->str:
    return next((c.upper() for c in p if c.isalpha()),"?")

def edge_flip(p:str)->str:
    alpha=[i for i,c in enumerate(p) if c.isalpha()]
    if not alpha:return p
    chars=list(p)
    chars[alpha[0]]=chars[alpha[0]].lower()
    chars[alpha[-1]]=chars[alpha[-1]].upper()
    return "".join(chars)

def tail_span(p:str,window:str):
    words=list(WORD_RE.finditer(p))
    if not words:
        return len(p),len(p)
    count=1 if window=="last_word" else 4
    first=words[max(0,len(words)-count)]
    last=words[-1]
    return first.start(),last.end()

def per_paragraph_tail_first(paragraphs:list[str],selected:list[int],identity:str,window:str):
    required=Counter(ch for ch in identity if ch.isalpha())
    out=list(paragraphs)
    positions=[]
    spans_by_para={}
    for pno in selected:
        p=out[pno-1]
        start,end=tail_span(p,window)
        spans_by_para[str(pno)]=[start,end]
        chars=list(p)
        found=Counter()
        for offset in range(start,end):
            ch=p[offset]
            u=ch.upper()
            if u in required and found[u]<required[u]:
                found[u]+=1
                if ch.islower():
                    chars[offset]=ch.upper()
                    positions.append({"paragraph":pno,"window":window,"window_start":start,"window_end":end,"offset_0based":offset,"letter":u,"original":ch})
                if found==required:
                    break
        out[pno-1]="".join(chars)
    return out,positions,spans_by_para

def selected_sets(paragraphs:list[str]):
    allp=list(range(1,len(paragraphs)+1))
    code=list(range(175,247))
    nonsign=[i for i,p in enumerate(paragraphs,1) if paragraph_initial(p) not in SIGN]
    fw=[i for i,p in enumerate(paragraphs,1) if paragraph_initial(p) in {"F","W"}]
    quads=[i for q in QUADS for i in q]
    finney=[231,232,233,235]
    return {
      "all_chapter":allp,
      "satoshi_code":code,
      "non_THOASIM_paragraphs":nonsign,
      "F_or_W_initial_paragraphs":fw,
      "three_authored_FFWW_quartets":quads,
      "embedded_Finney_FFW_W_paragraphs":finney
    }

def main()->int:
    # Known-example calibration for the shared first-occurrence transform.
    b2="I posted A similar message to the Basecamp, but had to also come visit you all here on Reddit."
    b2p,_,_=per_paragraph_tail_first([b2],[1],"YANG","last_four_words")
    # The final four tokens are "all here on Reddit"; only A and N occur
    # within this restricted tail window, so the expected partial marking is
    # All / oN. This checks the window selector without pretending it is the
    # complete Block-2 answer.
    assert b2p[0].endswith("you All here oN Reddit.")
    b29="A pleasant female voice."
    b29p,_,_=per_paragraph_tail_first([b29],[1],"AOI","last_four_words")
    assert b29p[0]=="A pleasant female vOIce."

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
      "scope_paragraph_counts":{k:len(v) for k,v in sets.items()},
      "identity_strings":list(IDENTITIES),
      "tail_windows":["last_word","last_four_words"],
      "modes":["tail_first_occurrence_only","same_plus_Stage1_edge_flip_on_selected_paragraphs"],
      "stage_one_vector":"PASS",
      "base_md5":{"LFLF":BASES[b"\n\n"],"CRLFCRLF":BASES[b"\r\n\r\n"]},
      "targets":[LIVE,OLD],
      "indices":list(range(6)),
      "hypotheses":{},
      "hits":[]
    }
    outdir=ROOT/"aoi_rbb_tail_word_candidates"
    outdir.mkdir(exist_ok=True)
    for scope,selected in sets.items():
      for identity in IDENTITIES:
       for window in ("last_word","last_four_words"):
        transformed,positions,spans_by_para=per_paragraph_tail_first(paragraphs,selected,identity,window)
        for mode in ("tail_first_occurrence_only","tail_first_plus_edge"):
          candidate=list(transformed)
          if mode.endswith("plus_edge"):
           for pno in selected:
            candidate[pno-1]=edge_flip(candidate[pno-1])
          key=f"{scope}__{identity.lower()}__{window}__{mode}"
          serials={}
          for join_name,sep in (("CRLFCRLF",b"\r\n\r\n"),("LFLF",b"\n\n")):
           body=sep.join(p.encode("utf-8") for p in candidate)
           digest=hashlib.md5(body).hexdigest()
           addresses={}
           for index in range(6):
            path=(44+btc.H,0+btc.H,0+btc.H,0,index)
            address=btc.addr_from_md5hex(digest,path)
            addresses[str(index)]=address
            if address in (LIVE,OLD):
             results["status"]="HIT_REQUIRES_INDEPENDENT_REPRODUCTION"
             hit={"hypothesis":key,"join":join_name,"index":index,"md5":digest,"address":address}
             results["hits"].append(hit)
             (outdir/f"{key}_{join_name}_i{index}.bin").write_bytes(body)
           serials[join_name]={"bytes":len(body),"md5":digest,"addresses_by_index":addresses}
          results["hypotheses"][key]={
           "scope":scope,
           "selected_paragraphs":selected,
           "selected_paragraph_count":len(selected),
           "identity":identity,
           "tail_window":window,
           "mode":mode,
           "position_changes":len(positions)+(len(selected)*2 if mode.endswith("plus_edge") else 0),
           "first_occurrence_positions":positions,
           "tail_spans_by_paragraph":spans_by_para,
           "serializations":serials
          }
    (ROOT/"aoi_rbb_tail_word_results.json").write_text(json.dumps(results,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(results,indent=2,sort_keys=True))
    return 0

if __name__=="__main__":
    raise SystemExit(main())

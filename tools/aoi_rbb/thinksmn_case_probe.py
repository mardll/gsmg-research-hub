#!/usr/bin/env python3
"""Test THINKSMN as a first-occurrence case-code on the exact Satoshi Code selector.

The identity string THINKSMN is derived as an anagram of the final letters
INKSTNMH from the eight paragraphs outside THOASIM in Satoshi Code. This is an
explicit hypothesis, not an established decode.

Scopes are restricted to the selected 8/7 paragraphs as one ordered stream,
each selected paragraph independently, or each selected paragraph's last four
words. Repeated N multiplicity is preserved.
"""
from __future__ import annotations
from collections import Counter
import hashlib, json, re, sys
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
IDENTITY="THINKSMN"
SETS={
 "Satoshi_Code_non_THOASIM_exceptions_8":[182,209,215,231,232,233,235,236],
 "Satoshi_Code_non_THOASIM_exceptions_without_instruction_7":[182,209,215,231,232,233,235]
}
WORD_RE=re.compile(r"[A-Za-z0-9]+(?:['’][A-Za-z0-9]+)*")


def upper_first_occurrences(paragraphs, selected, identity, scope):
    """Uppercase first occurrences with multiplicity in the chosen scope."""
    required=Counter(identity)
    positions=[]
    output=list(paragraphs)
    if scope=="selected_paragraphs_as_one_scope":
        found=Counter()
        for pno in selected:
            p=output[pno-1]
            chars=list(p)
            for offset,ch in enumerate(p):
                key=ch.upper()
                if key in required and found[key] < required[key]:
                    found[key]+=1
                    if ch.islower():
                        chars[offset]=ch.upper()
                        positions.append({"paragraph":pno,"offset_0based":offset,"letter":key,"original":ch,"scope":scope})
                    if found==required:
                        break
            output[pno-1]="".join(chars)
            if found==required:
                break
        missing={k:required[k]-found[k] for k in required if found[k]<required[k]}
        return output,positions,{"found":dict(found),"missing":missing}
    for pno in selected:
        p=output[pno-1]
        chars=list(p)
        if scope=="per_selected_paragraph":
            start,end=0,len(p)
        elif scope=="last_four_words_per_selected_paragraph":
            words=list(WORD_RE.finditer(p))
            if not words: continue
            start=words[max(0,len(words)-4)].start()
            end=words[-1].end()
        else:
            raise ValueError(scope)
        found=Counter()
        for offset in range(start,end):
            ch=p[offset]
            key=ch.upper()
            if key in required and found[key] < required[key]:
                found[key]+=1
                if ch.islower():
                    chars[offset]=ch.upper()
                    positions.append({"paragraph":pno,"offset_0based":offset,"letter":key,"original":ch,"scope":scope,"window":[start,end]})
                if found==required:
                    break
        output[pno-1]="".join(chars)
    return output,positions,{"scopes_processed":len(selected)}


def edge_flip(paragraph):
    alpha=[i for i,c in enumerate(paragraph) if c.isalpha()]
    if not alpha:return paragraph
    chars=list(paragraph)
    chars[alpha[0]]=chars[alpha[0]].lower()
    chars[alpha[-1]]=chars[alpha[-1]].upper()
    return "".join(chars)


def main():
    raw=CHAPTER.read_text(encoding="utf-8")
    assert "\r" not in raw
    paragraphs=raw.split("\n\n")
    assert len(paragraphs)==273
    assert sum(len(p) for p in paragraphs)+2*(len(paragraphs)-1)==45450
    for sep,want in BASES.items():
        got=hashlib.md5(sep.join(p.encode("utf-8") for p in paragraphs)).hexdigest()
        assert got==want,(repr(sep),got,want)
    assert btc.addr_from_md5hex(STAGE1_MD5)==STAGE1_ADDR

    # Calibration with known exact first-occurrence examples.
    b2="I posted A similar message to the Basecamp, but had to also come visit you all here on Reddit."
    def encode_sentence(text, identity):
        found=Counter(ch for ch in identity)
        used=Counter()
        chars=list(text)
        for i,ch in enumerate(text):
            u=ch.upper()
            if u in found and used[u]<found[u]:
                used[u]+=1
                if ch.islower():chars[i]=ch.upper()
        return "".join(chars)
    assert encode_sentence(b2,"YANG")=="I posted A similar messaGe to the Basecamp, but had to also come visit You all here oN Reddit."
    assert encode_sentence("A pleasant female voice.","AOI")=="A pleasant female vOIce."

    results={
      "status":"PASS_NO_HIT",
      "source":"ci/base_chapter_lf.txt",
      "identity_code":IDENTITY,
      "identity_source":{
        "selected_paragraphs":[182,209,215,231,232,233,235,236],
        "initials":"BCDFFWWW",
        "last_letters":"INKSTNMH",
        "anagram_exact":"THINKSMN",
        "multiplicity":{"N":2}
      },
      "selector_sets":SETS,
      "scopes":["selected_paragraphs_as_one_scope","per_selected_paragraph","last_four_words_per_selected_paragraph"],
      "modes":["first_occurrence_only","first_occurrence_plus_Stage1_edge_flip"],
      "joins":["CRLFCRLF","LFLF"],
      "indices":list(range(6)),
      "calibrations":{"Block2_YANG":"PASS","Block29_AOI":"PASS","StageOne":"PASS","base_MD5":"PASS"},
      "targets":[LIVE,OLD],
      "hypotheses":{},
      "hits":[]
    }
    outdir=ROOT/"aoi_rbb_thinksmn_candidates"
    outdir.mkdir(exist_ok=True)
    for set_name,selected in SETS.items():
        for scope in results["scopes"]:
            transformed,positions,scope_info=upper_first_occurrences(paragraphs,selected,IDENTITY,scope)
            for mode in results["modes"]:
                candidate=list(transformed)
                if mode.endswith("edge_flip"):
                    for pno in selected:
                        candidate[pno-1]=edge_flip(candidate[pno-1])
                key=f"{set_name}__{scope}__{mode}"
                serials={}
                for join_name,sep in (("CRLFCRLF",b"\r\n\r\n"),("LFLF",b"\n\n")):
                    body=sep.join(p.encode("utf-8") for p in candidate)
                    digest=hashlib.md5(body).hexdigest()
                    addresses={}
                    for index in range(6):
                        path=(44+btc.H,btc.H,btc.H,0,index)
                        addresses[str(index)]=btc.addr_from_md5hex(digest,path)
                    matches={i:a for i,a in addresses.items() if a in (LIVE,OLD)}
                    serials[join_name]={"bytes":len(body),"md5":digest,"addresses_by_index":addresses,"matches":matches}
                    for index,address in matches.items():
                        results["status"]="HIT_REQUIRES_INDEPENDENT_REPRODUCTION"
                        results["hits"].append({"hypothesis":key,"join":join_name,"index":int(index),"md5":digest,"address":address})
                        (outdir/f"{key}_{join_name}_i{index}.bin").write_bytes(body)
                results["hypotheses"][key]={
                  "selector":set_name,
                  "paragraphs":selected,
                  "scope":scope,
                  "mode":mode,
                  "first_occurrence_positions":positions,
                  "scope_info":scope_info,
                  "serializations":serials
                }
    (ROOT/"aoi_rbb_thinksmn_results.json").write_text(json.dumps(results,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(results,indent=2,sort_keys=True))
    return 0

if __name__=="__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""RBB nonce/identity-code probe derived from explicit Satoshi Code text.

Clue-derived codes:
- IM: paragraphs 193 and 199 explicitly call I and M nonces / read as "I am".
- TOM: paragraph 189 explicitly extracts TOM from M + the next two letters reversed.
- AHS: paragraph 211 explicitly says letters preceding BIT are AH and S (AHScoin).

The test uses the independently calibrated first-occurrence capitalization
operation from Block 2/YANG and Block 29/AOI. This is a limited hypothesis,
not an asserted RBB rule.
"""
from __future__ import annotations
from collections import Counter
import hashlib,json,re,sys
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
BASES={b"\n\n":"46a308c279540a33e977ea1f660e8458",b"\r\n\r\n":"bd07e6ee209c5ab65d874bbbcfccda18"}
CODES={
 "IM_explicit_nonces":"IM",
 "SMN_from_THINKSMN":"SMN",
 "TOM_explicit_extraction":"TOM",
 "AHS_from_BIT_predecessors":"AHS"
}
SETS={
 "Satoshi_Code_section":list(range(175,247)),
 "non_THOASIM_exceptions_8":[182,209,215,231,232,233,235,236],
 "non_THOASIM_exceptions_without_instruction_7":[182,209,215,231,232,233,235]
}
WORD_RE=re.compile(r"[A-Za-z0-9]+(?:['’][A-Za-z0-9]+)*")


def first_occurrence_scope(text,code):
    required=Counter(code)
    found=Counter()
    chars=list(text)
    positions=[]
    for i,ch in enumerate(text):
        key=ch.upper()
        if key in required and found[key]<required[key]:
            found[key]+=1
            if ch.islower():
                chars[i]=ch.upper()
                positions.append({"offset_0based":i,"letter":key,"original":ch})
            if found==required:
                break
    missing={k:required[k]-found[k] for k in required if found[k]<required[k]}
    return "".join(chars),positions,{"found":dict(found),"missing":missing}


def apply_scope(paragraphs,selected,code,scope):
    out=list(paragraphs)
    positions=[]
    if scope in ("Satoshi_Code_section","selected_paragraphs_as_one_scope"):
        joined="\u0000".join(paragraphs[p-1] for p in selected)
        transformed,local,info=first_occurrence_scope(joined,code)
        chunks=transformed.split("\u0000")
        assert len(chunks)==len(selected)
        for pno,txt in zip(selected,chunks):
            out[pno-1]=txt
        # map code offsets back to paragraph indices for transparent audit
        starts=[]
        cursor=0
        for pno in selected:
            starts.append((pno,cursor))
            cursor+=len(paragraphs[pno-1])+1
        for item in local:
            match=next((pno,start for pno,start in reversed(starts) if item["offset_0based"]>=start),None)
            if match:
                pno,start=match
                positions.append({"paragraph":pno,"offset_0based":item["offset_0based"]-start,"letter":item["letter"],"original":item["original"],"scope":scope})
        return out,positions,info
    for pno in selected:
        p=out[pno-1]
        if scope=="per_exception_paragraph":
            text=p; start=0
        elif scope=="last_four_words_per_exception":
            words=list(WORD_RE.finditer(p))
            if not words: continue
            start=words[max(0,len(words)-4)].start()
            text=p[start:words[-1].end()]
        elif scope=="last_word_per_exception":
            words=list(WORD_RE.finditer(p))
            if not words: continue
            start=words[-1].start()
            text=p[start:words[-1].end()]
        else:
            raise ValueError(scope)
        changed,local,info=first_occurrence_scope(text,code)
        out[pno-1]=p[:start]+changed+p[start+len(text):]
        positions.extend({"paragraph":pno,"offset_0based":start+x["offset_0based"],"letter":x["letter"],"original":x["original"],"scope":scope} for x in local)
    return out,positions,{"paragraphs_processed":len(selected)}


def edge_flip(p):
    alpha=[i for i,c in enumerate(p) if c.isalpha()]
    if not alpha:return p
    chars=list(p)
    chars[alpha[0]]=chars[alpha[0]].lower()
    chars[alpha[-1]]=chars[alpha[-1]].upper()
    return "".join(chars)


def encode_sentence(text,identity):
    return first_occurrence_scope(text,identity)[0]


def main():
    raw=CHAPTER.read_text(encoding="utf-8")
    assert "\r" not in raw
    paragraphs=raw.split("\n\n")
    assert len(paragraphs)==273
    assert sum(map(len,paragraphs))+2*(len(paragraphs)-1)==45450
    for sep,want in BASES.items():
        got=hashlib.md5(sep.join(p.encode("utf-8") for p in paragraphs)).hexdigest()
        assert got==want,(repr(sep),got,want)
    assert btc.addr_from_md5hex(STAGE1_MD5)==STAGE1_ADDR
    assert encode_sentence("I posted A similar message to the Basecamp, but had to also come visit you all here on Reddit.","YANG")=="I posted A similar messaGe to the Basecamp, but had to also come visit You all here oN Reddit."
    assert encode_sentence("A pleasant female voice.","AOI")=="A pleasant female vOIce."

    scopes=("Satoshi_Code_section","selected_paragraphs_as_one_scope","per_exception_paragraph","last_four_words_per_exception","last_word_per_exception")
    results={
      "status":"PASS_NO_HIT","source":"ci/base_chapter_lf.txt",
      "identity_codes":CODES,"selector_sets":SETS,"scopes":list(scopes),
      "modes":["first_occurrence_only","first_occurrence_plus_Stage1_edge_flip"],
      "joins":["CRLFCRLF","LFLF"],"indices":list(range(6)),
      "calibrations":{"Block2_YANG":"PASS","Block29_AOI":"PASS","StageOne":"PASS","base_MD5":"PASS"},
      "targets":[LIVE,OLD],"hypotheses":{},"hits":[]
    }
    outdir=ROOT/"aoi_rbb_nonce_identity_candidates"
    outdir.mkdir(exist_ok=True)
    for set_name,selected in SETS.items():
        for code_name,code in CODES.items():
            for scope in scopes:
                if scope=="Satoshi_Code_section" and set_name!="non_THOASIM_exceptions_8":
                    # This named scope intentionally represents the full subsection,
                    # independent of the narrower set selector.
                    scope_paragraphs=list(range(175,247))
                else:
                    scope_paragraphs=selected
                transformed,positions,scope_info=apply_scope(paragraphs,scope_paragraphs,code,scope)
                for mode in results["modes"]:
                    candidate=list(transformed)
                    if mode.endswith("edge_flip"):
                        for pno in scope_paragraphs:
                            candidate[pno-1]=edge_flip(candidate[pno-1])
                    key=f"{set_name}__{code_name}__{scope}__{mode}"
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
                      "selector":set_name,"paragraphs":scope_paragraphs,"code_name":code_name,"code":code,
                      "scope":scope,"mode":mode,"positions":positions,"scope_info":scope_info,"serializations":serials
                    }
    (ROOT/"aoi_rbb_nonce_identity_results.json").write_text(json.dumps(results,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(results,indent=2,sort_keys=True))
    return 0

if __name__=="__main__":
    raise SystemExit(main())

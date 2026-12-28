#!/usr/bin/env python3
"""Clue-grounded first-occurrence case probe, preserving letter multiplicity.

Calibration:
- Run-1 Block 2 encodes the letters of YANG at their first occurrences.
- Run-1 Block 29 encodes AOI in sentence 2 (A is already uppercase; O and I
  are the first occurrences of those letters in that sentence).

RBB candidates test names directly licensed by the Satoshi Code:
HAL FINNEY, THOMAS (Satoshi anagram), SATOSHI, and HAROLD THOMAS FINNEY.
Repeated letters are preserved: HALFINNEY selects two N positions and SATOSHI
selects two S positions. Candidate scopes: whole chapter and Satoshi Code.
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
SCOPES={"satoshi_code":(175,246),"whole_chapter":(1,273),"ffww_second_coming":(5,8),"ffww_purpose_grycoin":(93,96),"ffww_my_identity":(168,171)}
FFWW_GROUPS=((5,6,7,8),(93,94,95,96),(168,169,170,171))


def select_identity_occurrences(paragraphs:list[str],identity:str,start_p:int,end_p:int):
    required=Counter(ch for ch in identity.upper() if ch.isalpha())
    found=Counter()
    positions=[]
    for pno in range(start_p,end_p+1):
        paragraph=paragraphs[pno-1]
        for offset,ch in enumerate(paragraph):
            letter=ch.upper()
            if letter in required and found[letter] < required[letter]:
                positions.append({
                    "letter":letter,
                    "occurrence_number":found[letter]+1,
                    "paragraph":pno,
                    "offset_0based":offset,
                    "original":ch
                })
                found[letter]+=1
                if found==required:
                    break
        if found==required:
            break
    missing={letter:required[letter]-found[letter] for letter in required if found[letter]<required[letter]}
    return positions,missing


def uppercase_selected(paragraphs:list[str],positions:list[dict])->list[str]:
    out=list(paragraphs)
    for position in positions:
        pno=position["paragraph"]
        offset=position["offset_0based"]
        chars=list(out[pno-1])
        chars[offset]=chars[offset].upper()
        out[pno-1]="".join(chars)
    return out


def first_occurrence_encode(text:str,identity:str)->str:
    paragraphs=[text]
    positions,missing=select_identity_occurrences(paragraphs,identity,1,1)
    assert not missing,missing
    return uppercase_selected(paragraphs,positions)[0]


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
    for pno in {p for group in FFWW_GROUPS for p in group}:
        out[pno-1]=edge_flip(out[pno-1])
    return out


def calibrate_known_examples():
    block2="I posted A similar message to the Basecamp, but had to also come visit you all here on Reddit."
    assert first_occurrence_encode(block2,"YANG")=="I posted A similar messaGe to the Basecamp, but had to also come visit You all here oN Reddit."
    block29="A pleasant female voice."
    assert first_occurrence_encode(block29,"AOI")=="A pleasant female vOIce."
    return {"block2_first_occurrence_YANG":"PASS","block29_sentence2_first_occurrence_AOI":"PASS"}


def md5_body(paragraphs:list[str],sep:bytes)->str:
    return hashlib.md5(sep.join(p.encode("utf-8") for p in paragraphs)).hexdigest()


def main()->int:
    known_examples=calibrate_known_examples()
    raw=CHAPTER.read_text(encoding="utf-8")
    assert "\r" not in raw
    paragraphs=raw.split("\n\n")
    assert len(paragraphs)==273
    assert sum(map(len,paragraphs))+2*(len(paragraphs)-1)==45450
    for sep,want in BASES.items():
        got=hashlib.md5(sep.join(p.encode("utf-8") for p in paragraphs)).hexdigest()
        assert got==want,(repr(sep),got,want)
    assert btc.addr_from_md5hex(STAGE1_MD5)==STAGE1_ADDR

    candidates={}
    for scope,(start_p,end_p) in SCOPES.items():
        for identity in IDENTITIES:
            positions,missing=select_identity_occurrences(paragraphs,identity,start_p,end_p)
            if missing:
                raise ValueError(f"{scope}/{identity}: missing selected letters {missing}")
            transformed=uppercase_selected(paragraphs,positions)
            name=f"firstocc_{scope}_{identity.lower()}"
            candidates[name]={
                "identity":identity,
                "scope":scope,
                "scope_paragraphs":[start_p,end_p],
                "family":"first_occurrence_with_multiplicity",
                "selected_sequence_in_text_order":"".join(p["letter"] for p in positions),
                "positions":positions,
                "paragraphs":transformed
            }
            combined=combine_ffww_edges(transformed)
            candidates[f"ffww_edges_plus_{scope}_{identity.lower()}"]={
                "identity":identity,
                "scope":scope,
                "scope_paragraphs":[start_p,end_p],
                "family":"three_FFWW_STNM_groups_plus_first_occurrence_with_multiplicity",
                "selected_sequence_in_text_order":"".join(p["letter"] for p in positions),
                "positions":positions,
                "edge_paragraphs":[p for group in FFWW_GROUPS for p in group],
                "paragraphs":combined
            }

    results={
      "status":"PASS_NO_HIT",
      "source":"ci/base_chapter_lf.txt",
      "paragraphs":len(paragraphs),
      "scopes":{k:list(v) for k,v in SCOPES.items()},
      "identity_strings":list(IDENTITIES),
      "letter_multiplicity":"preserved; e.g. HALFINNEY has NN, SATOSHI has SS",
      "known_example_calibrations":known_examples,
      "stage1_vector":{"md5":STAGE1_MD5,"address_index_0":STAGE1_ADDR,"status":"PASS"},
      "base_md5":{"LFLF":BASES[b"\n\n"],"CRLFCRLF":BASES[b"\r\n\r\n"]},
      "targets":[LIVE,OLD],
      "indices":list(range(6)),
      "hypotheses":{},
      "hits":[]
    }
    outdir=ROOT/"aoi_rbb_case_code_candidates"
    outdir.mkdir(exist_ok=True)
    for name,item in candidates.items():
        candidate_paragraphs=item.pop("paragraphs")
        serials={}
        for join_name,sep in (("CRLFCRLF",b"\r\n\r\n"),("LFLF",b"\n\n")):
            body=sep.join(p.encode("utf-8") for p in candidate_paragraphs)
            digest=hashlib.md5(body).hexdigest()
            addresses={}
            for index in range(6):
                path=(44+btc.H,0+btc.H,0+btc.H,0,index)
                address=btc.addr_from_md5hex(digest,path)
                addresses[str(index)]=address
                if address in (LIVE,OLD):
                    results["status"]="HIT_REQUIRES_INDEPENDENT_REPRODUCTION"
                    hit={"hypothesis":name,"join":join_name,"index":index,"md5":digest,"address":address}
                    results["hits"].append(hit)
                    (outdir/f"{name}_{join_name}_i{index}.bin").write_bytes(body)
            serials[join_name]={"bytes":len(body),"md5":digest,"addresses_by_index":addresses}
        item["serializations"]=serials
        results["hypotheses"][name]=item

    (ROOT/"aoi_rbb_case_code_results.json").write_text(json.dumps(results,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(results,indent=2,sort_keys=True))
    return 0


if __name__=="__main__":
    raise SystemExit(main())

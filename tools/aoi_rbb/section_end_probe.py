#!/usr/bin/env python3
"""Section-boundary / two-sets-of-four probe from the Satoshi Code.

The Satoshi Code section has four lettered subsections (a-d). Their final
paragraphs end TENS; the four F/F/W/W paragraphs quoted from Hal Finney end
STNM. The chapter explicitly says to recognize signs at paragraph ends.

This script tests only these text-defined paragraph sets, not arbitrary subsets.
"""
from __future__ import annotations
import hashlib, json, sys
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
SETS={
 "section_final_paragraphs_TENS":[181,208,214,220],
 "subsection_heading_paragraphs_YINK":[176,182,209,215],
 "Finney_exception_paragraphs_STNM":[231,232,233,235],
 "section_final_plus_Finney_four":[181,208,214,220,231,232,233,235],
 "section_headings_plus_Finney_four":[176,182,209,215,231,232,233,235],
 "section_final_plus_Finney_plus_instruction":[181,208,214,220,231,232,233,235,236],
 "section_headings_plus_Finney_plus_instruction":[176,182,209,215,231,232,233,235,236],
 "non_THOASIM_Satoshi_Code_exceptions_8":[182,209,215,231,232,233,235,236],
 "non_THOASIM_Satoshi_Code_exceptions_without_instruction_7":[182,209,215,231,232,233,235]
}

def first_alpha(p):
    return next((i for i,c in enumerate(p) if c.isalpha()),None)

def last_alpha(p):
    return next((i for i in range(len(p)-1,-1,-1) if p[i].isalpha()),None)

def transform(paragraphs, selected, mode):
    selected=set(selected)
    out=list(paragraphs)
    for pno in selected:
        p=out[pno-1]
        chars=list(p)
        a,b=first_alpha(p),last_alpha(p)
        if mode in ("stage1_edge_flip","lower_initial_and_upper_final") and a is not None:
            chars[a]=chars[a].lower()
        if mode in ("stage1_edge_flip","lower_initial_and_upper_final","upper_final_only") and b is not None:
            chars[b]=chars[b].upper()
        if mode=="lower_initial_only" and a is not None:
            chars[a]=chars[a].lower()
        out[pno-1]="".join(chars)
    return out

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

    modes=("upper_final_only","stage1_edge_flip","lower_initial_only")
    # Direct sign-letter exception census inside the Satoshi Code:
    # ITASM are the recognized initials; exactly eight paragraphs remain.
    exception8=SETS["non_THOASIM_Satoshi_Code_exceptions_8"]
    exception_initials="".join(next((ch.upper() for ch in paragraphs[p-1] if ch.isalpha()),"?") for p in exception8)
    exception_endings="".join(next((ch.upper() for ch in reversed(paragraphs[p-1]) if ch.isalpha()),"?") for p in exception8)
    assert exception_initials=="BCDFFWWW", exception_initials
    assert exception_endings=="INKSTNMH", exception_endings
    assert sorted(exception_endings)==sorted("THINKSMN")
    result={
      "status":"PASS_NO_HIT",
      "source":"ci/base_chapter_lf.txt",
      "paragraph_count":len(paragraphs),
      "selector_sets":SETS,
      "end_signatures":{
        "subsection_headings":"YINK",
        "four_subsection_final_paragraphs":"TENS",
        "Finney_FFWW_paragraphs":"STNM",
        "section_final_plus_Finney":"TENSSTNM",
        "non_THOASIM_exception_paragraphs":{
          "paragraphs":exception8,
          "initials":exception_initials,
          "last_letters":exception_endings,
          "anagram_candidate":"THINKSMN",
          "anagram_exact":True
        }
      },
      "modes":list(modes),
      "joins":["CRLFCRLF","LFLF"],
      "indices":list(range(6)),
      "stage1_vector":"PASS",
      "base_md5_gates":"PASS",
      "targets":[LIVE,OLD],
      "hypotheses":{},
      "hits":[]
    }
    outdir=ROOT/"aoi_rbb_section_end_candidates"
    outdir.mkdir(exist_ok=True)
    for set_name,selected in SETS.items():
        for mode in modes:
            changed=transform(paragraphs,selected,mode)
            signatures={
              "initials":"".join(next((c.upper() for c in paragraphs[p-1] if c.isalpha()),"?") for p in selected),
              "last_alpha":"".join(next((c.upper() for c in reversed(paragraphs[p-1]) if c.isalpha()),"?") for p in selected)
            }
            serials={}
            for join_name,sep in (("CRLFCRLF",b"\r\n\r\n"),("LFLF",b"\n\n")):
                body=sep.join(p.encode("utf-8") for p in changed)
                digest=hashlib.md5(body).hexdigest()
                addresses={}
                for index in range(6):
                    path=(44+btc.H,btc.H,btc.H,0,index)
                    addresses[str(index)]=btc.addr_from_md5hex(digest,path)
                matches={i:a for i,a in addresses.items() if a in (LIVE,OLD)}
                serials[join_name]={"bytes":len(body),"md5":digest,"addresses_by_index":addresses,"matches":matches}
                for index,address in matches.items():
                    result["status"]="HIT_REQUIRES_INDEPENDENT_REPRODUCTION"
                    result["hits"].append({"selector":set_name,"mode":mode,"join":join_name,"index":int(index),"md5":digest,"address":address})
                    (outdir/f"{set_name}_{mode}_{join_name}_i{index}.bin").write_bytes(body)
            result["hypotheses"][f"{set_name}__{mode}"]={
              "paragraphs":selected,
              "count":len(selected),
              "mode":mode,
              "signatures":signatures,
              "serializations":serials
            }
    (ROOT/"aoi_rbb_section_end_results.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2,sort_keys=True))
    return 0

if __name__=="__main__":
    raise SystemExit(main())

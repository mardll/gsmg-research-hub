#!/usr/bin/env python3
"""Audit the hierarchical rule that selects the three authored FFWW quartets.

Rule under test:
For each Roman-numeral top-level part (I, II, III), inspect its first
numbered subsection. After any immediately following I-initial introductory
paragraphs, the first contiguous four-paragraph FFWW run is the relevant
signature block. This must produce exactly paragraphs 5-8, 93-96, 168-171,
each ending STNM, while excluding the interrupted Finney quotation in
subsection 2 of Part III.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/"ci"/"base_chapter_lf.txt"
ROMAN_HEADING=re.compile(r"^[IVX]+\.\s+")
NUM_HEADING=re.compile(r"^\d+\.\s+")
ALPHA=re.compile(r"[A-Za-z]")


def initial(text:str)->str:
    m=ALPHA.search(text)
    return m.group(0).upper() if m else "?"

def final_alpha(text:str)->str:
    hits=list(ALPHA.finditer(text))
    return hits[-1].group(0).upper() if hits else "?"

def main()->int:
    raw=SOURCE.read_text(encoding="utf-8")
    assert "\r" not in raw
    paragraphs=raw.split("\n\n")
    assert len(paragraphs)==273

    top=[i for i,p in enumerate(paragraphs) if ROMAN_HEADING.match(p.strip())]
    assert len(top)==3,top
    parts=[]
    selected=[]
    for part_index,start in enumerate(top):
        end=top[part_index+1] if part_index+1<len(top) else len(paragraphs)
        numeric=[i for i in range(start+1,end) if NUM_HEADING.match(paragraphs[i].strip())]
        assert numeric, f"no numbered subsection in part starting at {start+1}"
        sub_start=numeric[0]
        sub_end=numeric[1] if len(numeric)>1 else end
        group=None
        for i in range(sub_start+1,sub_end-3):
            initials="".join(initial(paragraphs[j]) for j in range(i,i+4))
            if initials=="FFWW":
                group=list(range(i+1,i+5))
                break
        assert group is not None, f"no FFWW run in first numbered subsection at paragraph {sub_start+1}"
        intro=list(range(sub_start+2,group[0]))
        intro_initials=[initial(paragraphs[p-1]) for p in intro]
        assert all(x=="I" for x in intro_initials), (group,intro,intro_initials)
        finals="".join(final_alpha(paragraphs[p-1]) for p in group)
        assert finals=="STNM",(group,finals)
        selected.append(group)
        parts.append({
            "part_heading_paragraph":start+1,
            "part_heading":paragraphs[start].strip(),
            "first_subsection_heading_paragraph":sub_start+1,
            "first_subsection_heading":paragraphs[sub_start].strip(),
            "I_intro_paragraphs":intro,
            "I_intro_initials":"".join(intro_initials),
            "selected_FFWW_paragraphs":group,
            "selected_initials":"FFWW",
            "selected_final_letters":finals
        })

    expected=[[5,6,7,8],[93,94,95,96],[168,169,170,171]]
    assert selected==expected,selected

    # Confirm the reprinted Finney passage sits in the second numbered
    # subsection of Part III and is interrupted by I (FFWIW), not selected.
    finney=[231,232,233,234,235]
    finney_initials="".join(initial(paragraphs[p-1]) for p in finney)
    assert finney_initials=="FFWIW",finney_initials
    assert not any(set(finney).issubset(set(g)) for g in selected)

    result={
      "status":"PASS_STRUCTURAL_SELECTOR",
      "paragraph_count":len(paragraphs),
      "top_level_parts":parts,
      "selected_groups":selected,
      "selected_group_count":len(selected),
      "all_selected_initials":"FFWW",
      "all_selected_tails":"STNM",
      "embedded_Finney_quote":{"paragraphs":finney,"initials":finney_initials,"selected":False},
      "interpretation":"The first numbered subsection of each Roman-numeral part yields exactly one authored contiguous FFWW/STNM group after its I-initial introduction. This explains the three groups structurally; it does not specify the Stage-Two letter positions to mutate."
    }
    (ROOT/"aoi_rbb_section_selector_audit.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))
    return 0

if __name__=="__main__":
    raise SystemExit(main())

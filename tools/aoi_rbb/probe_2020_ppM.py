#!/usr/bin/env python3
"""Bounded RBB probe for the paragraph-15 2020 / paragraph-73 ppM lead.

Hypothesis:
- paragraph 15 "2020." is a clue to the 20th alphabet letter T twice;
- paragraph 73 has matching T...t alphabetic paragraph edges;
- ppM supplies a planted M seed;
- the paragraph contains an in-order THOMAS embedding:
  T=Tell[0], H=the[1], O=Aoi[1], M=ppM[2], A=again[0], S=sure[0].
- test the Block-29 name-marking capitals (H,O,A,S; M is already upper, T is
  already the anchor) alone, and combined with Stage-One edge transport on
  paragraph 73 and/or its two internal <br> line segments.

This is a hypothesis matrix, not a broad search. It enumerates 5 explicit
marking modes x 4 internal-break renderings x 2 outer paragraph joins = 40
candidate documents. Index 0 only, both known RBB escrow addresses.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import btc  # noqa: E402

CHAPTER = ROOT / "ci" / "base_chapter_lf.txt"
LIVE = "14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W"
OLD = "1EFojcAo2vbhRGCGCa7q8Wwvzss28mhQYC"
STAGE1_MD5 = "9dd2efb9bc976c2095bd534d7b8d431c"
STAGE1_ADDRESS = "19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN"

# Independently certified base digests from the exact 273-paragraph corpus.
BASE_MD5 = {
    ("none", "LF"): "48d318202691ffb873e00b63196eaf36",
    ("none", "CRLF"): "f74e8e0122e114fe13c89a3bba25294a",
    ("space", "LF"): "6bc77881b2eeb1298701d771f8330844",
    ("space", "CRLF"): "2979ce16480d92d5f229d7b3dc16aabb",
    ("LF", "LF"): "46a308c279540a33e977ea1f660e8458",
    ("LF", "CRLF"): "bd07e6ee209c5ab65d874bbbcfccda18",
    ("CRLF", "LF"): "52be2f2c6a51020960d50adb470230ea",
    ("CRLF", "CRLF"): "db11a7fdba7b4867a24445a7a30709b8",
}


def md5(data: bytes) -> str:
    return hashlib.md5(data).hexdigest()


def locate_word(text: str, word: str, start: int = 0) -> tuple[int, int]:
    match = re.search(r"(?<![A-Za-z])" + re.escape(word) + r"(?![A-Za-z])", text[start:])
    if not match:
        raise AssertionError(f"Cannot locate word {word!r}")
    return start + match.start(), start + match.end()


def alpha_edges(text: str) -> tuple[int, int]:
    positions = [i for i, ch in enumerate(text) if ch.isalpha()]
    if not positions:
        raise ValueError("Unit has no alphabetic letters")
    return positions[0], positions[-1]


def render_internal_breaks(text: str, mode: str) -> str:
    replacement = {"none": "", "space": " ", "LF": "\\n", "CRLF": "\\r\\n"}[mode]
    return text.replace("\\n", replacement)


def set_lower(chars: list[str], i: int) -> None:
    chars[i] = chars[i].lower()


def set_upper(chars: list[str], i: int) -> None:
    chars[i] = chars[i].upper()


def stage1_edge_transport(text: str) -> str:
    chars = list(text)
    first, last = alpha_edges(text)
    set_lower(chars, first)
    set_upper(chars, last)
    return "".join(chars)


def stage1_line_transport(text: str) -> str:
    lines = text.split("\n")
    out = []
    for line in lines:
        out.append(stage1_edge_transport(line))
    return "\n".join(out)


def main() -> int:
    raw = CHAPTER.read_text(encoding="utf-8")
    assert "\r" not in raw, "The stored source must be LF normalized"
    paragraphs = raw.split("\n\n")
    assert len(paragraphs) == 273
    assert paragraphs[14] == '"2020."'
    p73 = paragraphs[72]
    lines = p73.split("\n")
    assert len(lines) == 2
    assert "ppM" in p73 and p73.startswith('"Tell') and p73.endswith("past'\".")

    # Find the ordered THOMAS embedding. T is the paragraph/sentence anchor;
    # H, O, M, A, S are the following letter sites, with M already upper-case.
    tell_start, _ = locate_word(p73, "Tell")
    the_start, _ = locate_word(p73, "the", p73.index("of "))
    aoi_start, _ = locate_word(p73, "Aoi")
    ppm_start, _ = locate_word(p73, "ppM")
    again_start, _ = locate_word(p73, "again")
    sure_start, _ = locate_word(p73, "sure")
    name_positions = {
        "T": tell_start,
        "H": the_start + 1,
        "O": aoi_start + 1,
        "M": ppm_start + 2,
        "A": again_start,
        "S": sure_start,
    }
    assert [p73[i].upper() for i in name_positions.values()] == list("THOMAS")
    assert p73[name_positions["M"]] == "M"
    assert p73[name_positions["T"]] == "T"

    paragraph_first, paragraph_last = alpha_edges(p73)
    line_edges = [alpha_edges(line) for line in lines]
    # The whole paragraph is T...t, which is the two-20 signal under A=1..Z=26.
    assert p73[paragraph_first] == "T" and p73[paragraph_last] == "t"

    # Name marking: keep the T anchor and planted M seed; capitalize H/O/A/S.
    mark_positions = [name_positions[c] for c in "HOAS"]

    modes = {
        "N0_name_marks_only": [],
        "N1_stage1_paragraph_edges": ["paragraph"],
        "N2_stage1_line_edges": ["lines"],
        "N3_name_plus_paragraph_edges": ["name", "paragraph"],
        "N4_name_plus_line_edges": ["name", "lines"],
    }

    base_hashes = {}
    results = {
        "status": "PASS_NO_HIT",
        "source": "ci/base_chapter_lf.txt",
        "paragraph_count": len(paragraphs),
        "selection_clue": {
            "p15": paragraphs[14],
            "p73_edges": {
                "first": {"char": p73[paragraph_first], "offset_in_paragraph": paragraph_first},
                "last": {"char": p73[paragraph_last], "offset_in_paragraph": paragraph_last}
            },
            "ordered_THOMAS_embedding": {
                letter: name_positions[letter]
                for letter in name_positions
            },
            "word_sites": {
                "T": p73[name_positions["T"]:name_positions["T"]+4],
                "H": p73[name_positions["H"]-1:name_positions["H"]+2],
                "O": p73[name_positions["O"]-1:name_positions["O"]+2],
                "M": p73[name_positions["M"]-2:name_positions["M"]+1],
                "A": p73[name_positions["A"]:name_positions["A"]+5],
                "S": p73[name_positions["S"]:name_positions["S"]+4]
            }
        },
        "targets": [LIVE, OLD],
        "derivation_indices": [0],
        "base_md5": base_hashes,
        "hypotheses": {},
        "hits": []
    }

    # Validate every one of the eight exact base renderings before altering case.
    for br_mode in ("none", "space", "LF", "CRLF"):
        for join_mode, outer in (("LF", b"\n\n"), ("CRLF", b"\r\n\r\n")):
            body_paras = list(paragraphs)
            if br_mode == "none":
                body_paras[72] = "".join(lines)
            elif br_mode == "space":
                body_paras[72] = " ".join(lines)
            elif br_mode == "LF":
                body_paras[72] = "\n".join(lines)
            else:
                body_paras[72] = "\r\n".join(lines)
            got = md5(outer.join(p.encode("utf-8") for p in body_paras))
            expected = BASE_MD5[(br_mode, join_mode)]
            assert got == expected, (br_mode, join_mode, got, expected)
            base_hashes[f"{br_mode}/{join_mode}"] = got

    assert btc.addr_from_md5hex(STAGE1_MD5) == STAGE1_ADDRESS

    for mode_name, ops in modes.items():
        mode_result = {"paragraphs_modified": [73], "serializations": {}}
        for br_mode in ("none", "space", "LF", "CRLF"):
            for join_mode, outer in (("LF", b"\n\n"), ("CRLF", b"\r\n\r\n")):
                # Start from exact paragraph bytes, using fresh copies for every candidate.
                body_paras = list(paragraphs)
                chars = list(p73)
                if "name" in ops:
                    for pos in mark_positions:
                        set_upper(chars, pos)
                p_text = "".join(chars)

                if "paragraph" in ops:
                    p_text = stage1_edge_transport(p_text)

                if "lines" in ops:
                    p_text = stage1_line_transport(p_text)

                if br_mode == "none":
                    p_text = p_text.replace("\n", "")
                elif br_mode == "space":
                    p_text = p_text.replace("\n", " ")
                elif br_mode == "CRLF":
                    p_text = p_text.replace("\n", "\r\n")
                # LF mode keeps the normalized single LF.
                body_paras[72] = p_text
                body = outer.join(p.encode("utf-8") for p in body_paras)
                digest = md5(body)
                address = btc.addr_from_md5hex(digest)
                hit = address in (LIVE, OLD)
                entry = {
                    "md5": digest,
                    "address_index_0": address,
                    "match": hit,
                    "utf8_bytes": len(body)
                }
                mode_result["serializations"][f"{br_mode}/{join_mode}"] = entry
                if hit:
                    results["status"] = "HIT_REQUIRES_INDEPENDENT_REPRODUCTION"
                    results["hits"].append({
                        "hypothesis": mode_name,
                        "serialization": f"{br_mode}/{join_mode}",
                        **entry
                    })
                    out_dir = ROOT / "aoi_rbb_ppM_hits"
                    out_dir.mkdir(exist_ok=True)
                    (out_dir / f"{mode_name}_{br_mode}_{join_mode}.txt").write_bytes(body)
        results["hypotheses"][mode_name] = mode_result

    out_file = ROOT / "aoi_rbb_2020_ppM_probe.json"
    out_file.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

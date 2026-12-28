#!/usr/bin/env python3
"""Probe the exact nonce positions named in the Satoshi Code explanation.

Paragraph 189 points to the M inside Nakamoto and says the two following
letters, read backward, give TOM. Paragraphs 183 and 190 identify the I in
Finney (or the II ending) as the missing I in THOMAS.

This test does NOT use first-occurrence scanning. It modifies only those
explicitly referenced positions, using Block-29-style uppercasing. It tests
six exact readings x eight byte serializations = 48 candidate documents.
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


def word_span(text: str, word: str, occurrence: int = 0) -> tuple[int, int]:
    matches = list(re.finditer(r"(?<![A-Za-z])" + re.escape(word) + r"(?![A-Za-z])", text))
    if occurrence >= len(matches):
        raise AssertionError(f"Cannot find {word!r} occurrence {occurrence}")
    return matches[occurrence].span()


def set_upper(text: str, positions: list[int]) -> str:
    chars = list(text)
    for pos in positions:
        chars[pos] = chars[pos].upper()
    return "".join(chars)


def render_internal_breaks(text: str, mode: str) -> str:
    replacement = {"none": "", "space": " ", "LF": "\n", "CRLF": "\r\n"}[mode]
    return text.replace("\n", replacement)


def main() -> int:
    raw = CHAPTER.read_text(encoding="utf-8")
    assert "\r" not in raw
    paragraphs = raw.split("\n\n")
    assert len(paragraphs) == 273
    assert sum(p.count("\n") for p in paragraphs) == 10

    # The quoted author explanation appears at these exact paragraph numbers.
    p183 = paragraphs[182]  # Harold Thomas Finney II
    p189 = paragraphs[188]  # M in Satoshi -> Nakamoto -> TOM
    p190 = paragraphs[189]  # missing I in Thomas -> Finney or II

    assert "Harold Thomas Finney II" in p183
    assert "Nakamoto" in p189 and "two letters following that M" in p189
    assert "Finney" in p190 and "double form" in p190

    # Exact character positions are derived from the named words, not guessed.
    n_start, _ = word_span(p189, "Nakamoto")
    n_m = n_start + 4
    n_o = n_start + 5
    n_t = n_start + 6
    assert p189[n_m:n_m+3] == "mot"

    f183_start, _ = word_span(p183, "Finney")
    f183_i = f183_start + 1
    ii183_start, _ = word_span(p183, "II")
    ii183_positions = [ii183_start, ii183_start + 1]

    f190_start, _ = word_span(p190, "Finney")
    f190_i = f190_start + 1
    ii190_start, _ = word_span(p190, "II")
    ii190_positions = [ii190_start, ii190_start + 1]

    assert p183[f183_i] == "i" and p190[f190_i] == "i"
    assert p183[ii183_positions[0]:ii183_positions[1]+1] == "II"
    assert p190[ii190_positions[0]:ii190_positions[1]+1] == "II"

    # Each case-marking variant is a literal consequence of the author-named
    # source words: M alone; M+I in the original full name; M+I in the gloss;
    # or capitalization of the reversed-TOM source fragment MOT, with/without I.
    variants = {
        "V1_M_only_in_Nakamoto": {189: [n_m]},
        "V2_M_plus_I_in_original_Finney": {189: [n_m], 183: [f183_i]},
        "V3_M_plus_I_in_explanatory_Finney": {189: [n_m], 190: [f190_i]},
        "V4_MOT_in_Nakamoto_to_spell_TOM_backwards": {189: [n_m, n_o, n_t]},
        "V5_MOT_plus_I_in_original_Finney": {189: [n_m, n_o, n_t], 183: [f183_i]},
        "V6_MOT_plus_I_in_explanatory_Finney": {189: [n_m, n_o, n_t], 190: [f190_i]},
    }

    location_info = {
        "M_in_Nakamoto": {"paragraph": 189, "offset_0based": n_m, "original": p189[n_m], "context": p189[n_start:n_start+7]},
        "two_letters_after_M": {"paragraph": 189, "offsets_0based": [n_o, n_t], "original": p189[n_o:n_t+1], "reversed": p189[n_o:n_t+1][::-1]},
        "I_in_original_full_name_Finney": {"paragraph": 183, "offset_0based": f183_i, "original": p183[f183_i]},
        "II_in_original_full_name": {"paragraph": 183, "offsets_0based": ii183_positions, "original": "II"},
        "I_in_explanatory_Finney": {"paragraph": 190, "offset_0based": f190_i, "original": p190[f190_i]},
        "II_in_explanatory_quote": {"paragraph": 190, "offsets_0based": ii190_positions, "original": "II"}
    }

    # Validate all eight untouched byte renderings before changing any case.
    base = {}
    for br_mode in ("none", "space", "LF", "CRLF"):
        rendered = [render_internal_breaks(p, br_mode) for p in paragraphs]
        for join_name, sep in (("LF", b"\n\n"), ("CRLF", b"\r\n\r\n")):
            got = md5(sep.join(p.encode("utf-8") for p in rendered))
            expected = BASE_MD5[(br_mode, join_name)]
            assert got == expected, (br_mode, join_name, got, expected)
            base[f"{br_mode}/{join_name}"] = got

    assert btc.addr_from_md5hex(STAGE1_MD5) == STAGE1_ADDRESS

    result = {
        "status": "PASS_NO_HIT",
        "source": "ci/base_chapter_lf.txt",
        "paragraph_count": 273,
        "internal_break_count": 10,
        "preflight_base_md5": base,
        "stage_one_calibration": {"md5": STAGE1_MD5, "address_index_0": STAGE1_ADDRESS, "status": "PASS"},
        "explicit_nonce_positions": location_info,
        "targets": [LIVE, OLD],
        "derivation_indices": [0],
        "variants": {},
        "hits": []
    }
    out_dir = ROOT / "aoi_rbb_nonce_position_hits"
    out_dir.mkdir(exist_ok=True)

    for name, mapping in variants.items():
        v = {"modified_positions": {}, "serializations": {}}
        for pno, offsets in mapping.items():
            v["modified_positions"][str(pno)] = [
                {"offset_0based": pos, "before": paragraphs[pno-1][pos], "after": paragraphs[pno-1][pos].upper()}
                for pos in offsets
            ]
        for br_mode in ("none", "space", "LF", "CRLF"):
            changed = list(paragraphs)
            for pno, offsets in mapping.items():
                changed[pno-1] = set_upper(changed[pno-1], offsets)
            rendered = [render_internal_breaks(p, br_mode) for p in changed]
            for join_name, sep in (("LF", b"\n\n"), ("CRLF", b"\r\n\r\n")):
                body = sep.join(p.encode("utf-8") for p in rendered)
                digest = md5(body)
                address = btc.addr_from_md5hex(digest)
                hit = address in (LIVE, OLD)
                entry = {
                    "md5": digest,
                    "address_index_0": address,
                    "match": hit,
                    "utf8_bytes": len(body)
                }
                v["serializations"][f"{br_mode}/{join_name}"] = entry
                if hit:
                    result["status"] = "HIT_REQUIRES_INDEPENDENT_REPRODUCTION"
                    result["hits"].append({"variant": name, "serialization": f"{br_mode}/{join_name}", **entry})
                    (out_dir / f"{name}_{br_mode}_{join_name}.bin").write_bytes(body)
        result["variants"][name] = v

    out = ROOT / "aoi_rbb_nonce_position_results.json"
    out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

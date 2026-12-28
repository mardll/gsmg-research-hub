#!/usr/bin/env python3
"""Small hypothesis matrix for the RBB Reverse Turing Test clue.

# Workflow runs structural section-selector audit after the per-paragraph, sentence, and final-word probes.
# Oracle files are pinned in the repository by Git blob object ID.

Independent address recomputation, first-occurrence probes (duplicate-letter multiplicity; paragraph scopes and independent per-paragraph mode), and the THISTWO permutation-null audit are run by companion workflow steps.

No lexical wordlist search. Uses the Stage-One edge case-flip operation on
explicitly clue-derived paragraph sets only, with a strict byte/crypto gate.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
import btc  # noqa: E402

CHAPTER = REPO / "ci" / "base_chapter_lf.txt"
LIVE_TARGET = "14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W"
OLD_TARGET = "1EFojcAo2vbhRGCGCa7q8Wwvzss28mhQYC"
EXPECTED = {
    b"\n\n": "46a308c279540a33e977ea1f660e8458",
    b"\r\n\r\n": "bd07e6ee209c5ab65d874bbbcfccda18",
}
STAGE1_MD5 = "9dd2efb9bc976c2095bd534d7b8d431c"
STAGE1_ADDRESS = "19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN"
SIGN_LETTERS = set("ITASM")


def edge_flip(paragraph: str) -> str:
    alpha = [i for i, c in enumerate(paragraph) if c.isalpha()]
    if not alpha:
        return paragraph
    chars = list(paragraph)
    first, last = alpha[0], alpha[-1]
    chars[first] = chars[first].lower()
    chars[last] = chars[last].upper()
    return "".join(chars)


def transformed_body(paragraphs: list[str], selected_1based: list[int], sep: bytes) -> bytes:
    selected = set(selected_1based)
    # Every candidate is built from an untouched source list. No mutate/restore path.
    candidate = [
        edge_flip(p) if i + 1 in selected else p
        for i, p in enumerate(paragraphs)
    ]
    return sep.join(p.encode("utf-8") for p in candidate)


def main() -> int:
    raw = CHAPTER.read_text(encoding="utf-8")
    assert "\r" not in raw, "Expected normalized LF source fixture"
    paragraphs = raw.split("\n\n")
    assert len(paragraphs) == 273, len(paragraphs)
    assert sum(len(p) for p in paragraphs) + 2 * (len(paragraphs) - 1) == 45450

    # Verify both exact source serializations before deriving any candidate.
    base_hashes = {}
    for sep, expected in EXPECTED.items():
        digest = hashlib.md5(sep.join(p.encode("utf-8") for p in paragraphs)).hexdigest()
        assert digest == expected, (sep, digest, expected)
        base_hashes[repr(sep)] = digest

    # Wallet-oracle self-test, independent of the chapter candidate logic.
    assert btc.addr_from_md5hex(STAGE1_MD5) == STAGE1_ADDRESS

    # The paragraph selector hypotheses are intentionally explicit and small.
    candidates = {
        # Apply Stage-One selector to the eight paragraphs after the THISTWO signpost.
        # Non-ITASM initials in paragraphs 80-87 are V, W, B.
        "H1_non_ITASM_inside_eight": [81, 82, 87],
        # Competing reading: all eight paragraphs constitute the marked block.
        "H2_all_eight_paragraphs": list(range(80, 88)),
        # Wider reading: apply the same selector across THIS + TWO + the following 8.
        "H3_non_ITASM_inside_73_87": [74, 78, 79, 81, 82, 87],
        # Test each of the two four-paragraph units independently.
        "H4_first_four_only": [80, 81, 82, 83],
        "H5_second_four_only": [84, 85, 86, 87],
        # The two explicit adoption outcomes: voluntary adoption in ¶81 and forced adoption in ¶83.
        "H6_two_outcome_statements": [81, 83],
    }

    result = {
        "status": "PASS_NO_HIT" ,
        "source": str(CHAPTER.relative_to(REPO)),
        "paragraph_count": len(paragraphs),
        "base_md5": base_hashes,
        "stage1_calibration": {
            "md5": STAGE1_MD5,
            "address_index_0": STAGE1_ADDRESS,
            "status": "PASS",
        },
        "target_addresses": [LIVE_TARGET, OLD_TARGET],
        "derivation_indices": list(range(6)),
        "hypotheses": {},
        "hits": [],
    }

    out_dir = REPO / "aoi_rbb_probe_candidates"
    out_dir.mkdir(exist_ok=True)

    for name, selected in candidates.items():
        initials = "".join(
            next((c.upper() for c in paragraphs[i - 1] if c.isalpha()), "?")
            for i in selected
        )
        item = {"paragraphs": selected, "selected_initials": initials, "serializations": {}}
        for sep_name, sep in (("CRLFCRLF", b"\r\n\r\n"), ("LFLF", b"\n\n")):
            body = transformed_body(paragraphs, selected, sep)
            md5 = hashlib.md5(body).hexdigest()
            addresses = {}
            for index in range(6):
                path = (44 + btc.H, btc.H, btc.H, 0, index)
                addresses[str(index)] = btc.addr_from_md5hex(md5, path)
            matched = {i: a for i, a in addresses.items() if a in (LIVE_TARGET, OLD_TARGET)}
            item["serializations"][sep_name] = {
                "bytes": len(body),
                "md5": md5,
                "addresses_by_index": addresses,
                "matches": matched,
            }
            if matched:
                result["status"] = "HIT_REQUIRES_INDEPENDENT_REPRODUCTION"
                for index, address in matched.items():
                    hit = {"hypothesis": name, "serialization": sep_name, "md5": md5, "index": int(index), "address": address}
                    result["hits"].append(hit)
                (out_dir / f"{name}_{sep_name}.bin").write_bytes(body)
        result["hypotheses"][name] = item

    (REPO / "aoi_rbb_probe_results.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

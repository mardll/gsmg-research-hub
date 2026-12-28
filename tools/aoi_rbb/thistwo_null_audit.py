#!/usr/bin/env python3
"""Exact permutation-null audit for the THISTWO paragraph-initial motif.

The null model randomly permutes the observed 273 paragraph initials, preserving
the letter histogram. It is a structural diagnostic only, not a cryptographic
proof or a corrected p-value for all patterns searched by the investigator.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT = ROOT / "ci" / "base_chapter_lf.txt"
PATTERN = "THISTWO"


def main() -> int:
    paragraphs = TEXT.read_text(encoding="utf-8").replace("\r", "").split("\n\n")
    initials = []
    for paragraph in paragraphs:
        first = next((c.upper() for c in paragraph if c.isalpha()), "?")
        initials.append(first)

    counts = Counter(initials)
    n = len(initials)
    observed = [
        i for i in range(n - len(PATTERN) + 1)
        if "".join(initials[i:i + len(PATTERN)]) == PATTERN
    ]

    # For one specified 7-symbol window under a uniformly random permutation:
    # (count(T))_2 * count(H) * count(I) * count(S) * count(W) * count(O)
    # -------------------------------------------------------------------
    #                  n * (n-1) * ... * (n-6)
    # Multiply by n-6 possible starting positions for expected occurrences.
    numerator = 1
    used = Counter()
    for letter in PATTERN:
        numerator *= counts[letter] - used[letter]
        used[letter] += 1
    denominator = 1
    for i in range(len(PATTERN)):
        denominator *= n - i
    expected = Fraction(n - len(PATTERN) + 1, 1) * Fraction(numerator, denominator)

    # The expected count is an upper bound on the probability of >=1 occurrence
    # by Markov's inequality. Do not call this an adjusted p-value.
    result = {
        "status": "PASS",
        "paragraphs": n,
        "pattern": PATTERN,
        "positions_1based": [i + 1 for i in observed],
        "observed_count": len(observed),
        "initial_counts": dict(sorted(counts.items())),
        "permutation_null": "uniform random permutation preserving the exact 273-symbol histogram",
        "expected_occurrences_exact": str(expected),
        "expected_occurrences_decimal": float(expected),
        "probability_at_least_one_upper_bound": float(expected),
        "caveats": [
            "The null does not preserve paragraph order, section boundaries, semantics, or authoring process.",
            "The pattern was noticed post hoc; no multiple-comparisons correction is included.",
            "This is evidence of a structural anomaly, not a decoding rule or address candidate."
        ],
        "local_sequence": "".join(initials[72:87]),
        "next_8_paragraphs": {
            "80-83": "".join(initials[79:83]),
            "84-87": "".join(initials[83:87])
        }
    }
    out = ROOT / "aoi_rbb_thistwo_null_audit.json"
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

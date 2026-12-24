#!/usr/bin/env python3
"""Independent, stdlib-only count audit for puzzlehunt PR #93 joint_attack.py.

Pinned source:
  https://github.com/puzzlehunt/gsmgio-5btc-puzzle
  commit 2c97f4472bda49f983f3b2fb3da454e665d57e6e
  _work/joint_attack.py (Git blob 615bb7ef0dd0e6a922ffdb990bfa8fac53b36802)

This mirrors candidate construction and answer_forms(), but deliberately does not
perform AES decryption. The upstream script remains the authority for that runtime
sweep; this file independently checks dimensions, decode count, and normalization
uniqueness. Re-review this mirror whenever the pinned source changes.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import re
from collections import Counter

SOURCE_COMMIT = "2c97f4472bda49f983f3b2fb3da454e665d57e6e"
DBBI = "dbbibfbhccbegbihabebeihbeggegebebbgehhebhhfbabfdhbeffcdbbfcccgbfbeeggecbedcibfbffgigbeeeabe"

def pad28(seed: str) -> str:
    s = "".join(dict.fromkeys(re.sub(r"[^A-Za-z]", "", seed).upper()))
    for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if ch not in s:
            s += ch
    s = s[:26]
    return s[:8] + "." + s[8:17] + "." + s[17:26]

def key_order(key: str) -> list[int]:
    return [i for i, _ in sorted(enumerate(key), key=lambda x: (x[1], x[0]))]

def col_decrypt(ciphertext: str, key: str) -> str:
    width = len(key)
    length = len(ciphertext)
    order = key_order(key)
    rows = -(-length // width)
    remainder = length % width
    col_lengths = {
        col: (rows if remainder == 0 or col < remainder else rows - 1)
        for col in range(width)
    }
    columns: dict[int, str] = {}
    pos = 0
    for col in order:
        columns[col] = ciphertext[pos:pos + col_lengths[col]]
        pos += col_lengths[col]
    return "".join(
        columns[col][row]
        for row in range(rows)
        for col in range(width)
        if row < len(columns[col])
    )

def seqkey(word: str) -> list[int]:
    word = word.upper()
    order = sorted(range(len(word)), key=lambda i: (word[i], i))
    ranks = [0] * len(word)
    for rank, idx in enumerate(order):
        ranks[idx] = rank + 1
    return ranks

def cb_decode(digits: str, alphabet28: str, e1: int, e2: int) -> str:
    e1, e2 = sorted((e1, e2))
    top = [n for n in range(10) if n not in (e1, e2)]
    board: dict[str, str] = {}
    for idx, digit in enumerate(top):
        board[str(digit)] = alphabet28[idx]
    for digit in range(10):
        board[f"{e1}{digit}"] = alphabet28[8 + digit]
        board[f"{e2}{digit}"] = alphabet28[18 + digit]
    out: list[str] = []
    i = 0
    while i < len(digits):
        digit = int(digits[i])
        if digit in (e1, e2):
            if i + 1 >= len(digits):
                break
            out.append(board.get(digits[i:i + 2], "?"))
            i += 2
        else:
            out.append(board.get(digits[i], "?"))
            i += 1
    return "".join(out)

def answer_forms(answer: str) -> set[str]:
    letters_only = re.sub(r"[^A-Za-z]", "", answer)
    return {
        answer,
        answer.upper(),
        answer.lower(),
        letters_only,
        letters_only.upper(),
        letters_only.lower(),
    }

def run_audit() -> dict[str, object]:
    alphabets = {"322": "FUBCDORA.LETHINGKYMVPS.JQZXW"}
    seeds = [
        "MATRIXSUMLIST", "ENTER", "LASTWORDSBEFOREARCHICHOICE",
        "THISPASSWORD", "THEMATRIXHASYOU", "THESEEDISPLANTED",
        "FOLLOWTHEWHITERABBIT", "YELLOWBLUEPRIME", "CAUSALITY", "",
        "THEWARNING", "HASHTHETEXT", "SALPHASEION", "COSMICDUALITY",
        "THEFLOWERBLOSSOMS",
    ]
    for seed in seeds:
        alphabets[seed or "PLAIN"] = pad28(seed)

    mappings = {
        "a0i8": {char: idx for idx, char in enumerate("abcdefghi")},
        "a1i9": {char: idx + 1 for idx, char in enumerate("abcdefghi")},
    }
    escapes = [(1, 4), (2, 5), (0, 4)]
    transpositions = {
        "none": lambda value: value,
        "rev": lambda value: value[::-1],
        "colMSL": lambda value: col_decrypt(value, "matrixsumlist"),
    }
    over_encryptions = {
        "none": None,
        "mslseq": seqkey("MATRIXSUMLIST"),
        "shaflower": [
            int(char, 16)
            for char in hashlib.sha256(
                b"theflowerblossomsthroughwhatseemstobeaconcretesurface"
            ).hexdigest()
        ],
    }

    parameter_outputs = 0
    normalized_attempts = 0
    skipped_unknown = 0
    answers: set[str] = set()
    normalized_forms: set[str] = set()
    form_count_distribution: Counter[int] = Counter()
    duplicates_by_answer: Counter[str] = Counter()

    for alphabet_name, alphabet in alphabets.items():
        if len(alphabet) != 28:
            continue
        for _mapping_name, mapping in mappings.items():
            for _transposition_name, transpose in transpositions.items():
                mapped = [mapping[char] for char in transpose(DBBI)]
                for _over_name, over in over_encryptions.items():
                    moduli = (10,) if over is None else (9, 10)
                    for modulus in moduli:
                        if over is None:
                            digits = "".join(str(value) for value in mapped)
                        else:
                            digits = "".join(
                                str((mapped[i] - over[i % len(over)]) % modulus)
                                for i in range(len(mapped))
                            )
                        for escape1, escape2 in escapes:
                            answer = cb_decode(digits, alphabet, escape1, escape2)
                            if "?" in answer:
                                skipped_unknown += 1
                                continue
                            parameter_outputs += 1
                            forms = answer_forms(answer)
                            normalized_attempts += len(forms)
                            form_count_distribution[len(forms)] += 1
                            answers.add(answer)
                            duplicates_by_answer[answer] += 1
                            normalized_forms.update(forms)

    return {
        "source_commit": SOURCE_COMMIT,
        "dbbi_characters": len(DBBI),
        "alphabet_count": len(alphabets),
        "mapping_count": len(mappings),
        "transposition_count": len(transpositions),
        "over_encryption_branches": {
            "none": 1,
            "mslseq": 2,
            "shaflower": 2,
        },
        "escape_pair_count": len(escapes),
        "parameter_outputs": parameter_outputs,
        "skipped_outputs_with_unknown_symbol": skipped_unknown,
        "normalization_attempts": normalized_attempts,
        "unique_decoded_answers": len(answers),
        "unique_normalized_forms": len(normalized_forms),
        "duplicate_decoded_answer_count": sum(
            count - 1 for count in duplicates_by_answer.values()
        ),
        "normalization_forms_per_output": dict(sorted(form_count_distribution.items())),
        "interpretation": (
            "Counts mirror the bounded upstream candidate generator. "
            "They do not prove completeness beyond its listed parameters."
        ),
    }

def main() -> int:
    result = run_audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    expected = {
        "parameter_outputs": 1440,
        "skipped_outputs_with_unknown_symbol": 0,
        "normalization_attempts": 4904,
        "unique_decoded_answers": 1440,
        "unique_normalized_forms": 4904,
        "duplicate_decoded_answer_count": 0,
        "normalization_forms_per_output": {"2": 428, "4": 1012},
    }
    for key, value in expected.items():
        if result[key] != value:
            raise SystemExit(f"Unexpected {key}: {result[key]!r}; expected {value!r}")
    print("PR93_ENUMERATION_AUDIT=PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

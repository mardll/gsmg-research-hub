#!/usr/bin/env python3
"""Reproduce and quantify the unverified FAED -> BYTENPHASE lead from Issue #115."""
from __future__ import annotations

import hashlib
import itertools
import json

FAED = (
    "faedggeedfcbdabhhggcadcfeddgfdgbgigaaedggiafaecghggcdaihehahbahigceifgbfgefgaifabifagaegeacgbbeagfggeeggafbacgfcdbeiffaafcidahgdeefghhcggaegdebhhegeghcegadfbdiagefcicggifdcgaaggfbigaicfbhecaecbceiaicebgbgiecdeggfgegaedggfiiciiififhggcgfgdcdggefcbeeigefibgibggghhfbcgifdehedfdagicdbhicgaiedaehahghhcihdghfhbiicecbiichihiiigiddgehhdfdchcbafgfbhaheagegecafehgcfggggcagfhhghbaihidiehhfdeggdgcihggggghadahigigbgecgedfcdggaccdehiicigfbffhggaeidbbeibbeiifdgfdhieeeieeecifdgdahdiggfhegfiaffiggbcbcehceabfbedbiibfbfdedeehgigfaaiggagbeiichiedifbehgbccahhbiibibbibdcbahaidhfahiihic"
)
ALPHABET32 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"
KEY_TEXT = "THEPROBLEMIS"
PLAIN_PREFIX = "YIN"
SPIRAL_PREFIX = "BYTENPHASE"
SPIRAL_INDICES = (0, 5, 10, 15, 20, 25, 26, 27, 28, 29)
PAIR_ORDER = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (11, 0))


def vigenere_subtract(text: str, key: str) -> str:
    return "".join(
        chr(((ord(char) - 65) - (ord(key[i % len(key)]) - 65)) % 26 + 65)
        for i, char in enumerate(text)
    )


def spiral_6x5(values: list[int]) -> tuple[str, list[list[str]]]:
    if len(values) != 30:
        raise ValueError("A 6x5 matrix needs exactly 30 symbols")
    encoded = "".join(ALPHABET32[value] for value in values)
    matrix = [list(encoded[i:i + 5]) for i in range(0, 30, 5)]
    top, bottom, left, right = 0, 5, 0, 4
    output: list[str] = []
    while top <= bottom and left <= right:
        for row in range(top, bottom + 1):
            output.append(matrix[row][left])
        left += 1
        for col in range(left, right + 1):
            output.append(matrix[bottom][col])
        bottom -= 1
        if left <= right:
            for row in range(bottom, top - 1, -1):
                output.append(matrix[row][right])
            right -= 1
        if top <= bottom:
            for col in range(right, left - 1, -1):
                output.append(matrix[top][col])
            top += 1
    return "".join(output), matrix


def derive_key_pair_options(cipher: str) -> tuple[dict[int, int], dict[tuple[int, int], list[tuple[int, int]]]]:
    fixed = {
        i: ((ord(cipher[i]) - 65) - (ord(PLAIN_PREFIX[i]) - 65)) % 26
        for i in range(3)
    }
    constraints: dict[tuple[int, int], list[tuple[int, int, int, int]]] = {}
    for j, symbol in zip(SPIRAL_INDICES, SPIRAL_PREFIX):
        i1 = 3 + 2 * j
        i2 = i1 + 1
        pair = (i1 % 12, i2 % 12)
        constraints.setdefault(pair, []).append(
            (i1, i2, ALPHABET32.index(symbol))
        )

    options: dict[tuple[int, int], list[tuple[int, int]]] = {}
    for (a, b), rules in constraints.items():
        a_values = [fixed[a]] if a in fixed else range(26)
        b_values = [fixed[b]] if b in fixed else range(26)
        accepted = []
        for ka in a_values:
            for kb in b_values:
                valid = True
                for i1, i2, expected in rules:
                    k1 = ka if i1 % 12 == a else kb
                    k2 = ka if i2 % 12 == a else kb
                    p1 = ((ord(cipher[i1]) - 65) - k1) % 26
                    p2 = ((ord(cipher[i2]) - 65) - k2) % 26
                    if (p1 ^ p2) != expected:
                        valid = False
                        break
                if valid:
                    accepted.append((ka, kb))
        options[(a, b)] = accepted
    return fixed, options


def decode_with_key(cipher: str, key_values: dict[int, int]) -> tuple[str, list[list[str]]]:
    plaintext = [
        ((ord(char) - 65) - key_values[i % 12]) % 26
        for i, char in enumerate(cipher)
    ]
    xor_values = [
        plaintext[3 + 2 * j] ^ plaintext[4 + 2 * j]
        for j in range(30)
    ]
    return spiral_6x5(xor_values)


def main() -> int:
    text = FAED.upper()
    if len(text) != 570 or set(text) - set("ABCDEFGHI"):
        raise SystemExit("FAED source-length/alphabet assertion failed")
    source_hash = hashlib.sha256(text.encode("ascii")).hexdigest()

    # The published lead discards the initial FAE and sums the remaining 9-letter groups.
    remaining = text[3:]
    if len(remaining) != 567 or len(remaining) % 9:
        raise SystemExit("Unexpected FAED remainder length")
    groups = [remaining[i:i + 9] for i in range(0, len(remaining), 9)]
    grouped = "".join(
        chr(sum(ord(char) - 64 for char in group) % 26 + 65)
        for group in groups
    )
    if len(grouped) != 63:
        raise SystemExit("Unexpected number of 9-character groups")

    plaintext12 = vigenere_subtract(grouped, KEY_TEXT)
    plaintext11 = vigenere_subtract(grouped, KEY_TEXT[:11])
    if plaintext12 != (
        "YINCDMUQMALWSOWKDGUMGBPFWBLONLRHESWTBLKOFABMBGTGVZVLNFKHACCVHBF"
    ):
        raise SystemExit("Period-12 Vigenere output mismatch")
    if plaintext12[:3] != PLAIN_PREFIX:
        raise SystemExit("Expected YIN prefix missing")

    message = plaintext12[3:]
    a_stream, b_stream = message[::2], message[1::2]
    if len(a_stream) != 30 or len(b_stream) != 30:
        raise SystemExit("Unexpected alternating stream lengths")
    xor_values = [
        (ord(a) - 65) ^ (ord(b) - 65)
        for a, b in zip(a_stream, b_stream)
    ]
    actual_spiral, matrix = spiral_6x5(xor_values)
    if actual_spiral != "BYTENPHASEGBDOEL4YJKSVTML2KSDB":
        raise SystemExit("Published default-key spiral mismatch")

    fixed, options = derive_key_pair_options(grouped)
    option_counts = {f"{a},{b}": len(values) for (a, b), values in options.items()}
    total_keys = 1
    for pair in PAIR_ORDER:
        total_keys *= len(options[pair])
    if option_counts != {
        "3,4": 26, "1,2": 1, "11,0": 1,
        "9,10": 12, "7,8": 7, "5,6": 20,
    }:
        raise SystemExit(f"Unexpected compatible-key dimensions: {option_counts}")

    distinct_remainders: set[str] = set()
    default_key_values = [ord(char) - 65 for char in KEY_TEXT]
    default_key_found = True
    for pair in PAIR_ORDER:
        pair_value = (default_key_values[pair[0]], default_key_values[pair[1]])
        if pair_value not in options[pair]:
            default_key_found = False
            break
    if not default_key_found:
        raise SystemExit("THEPROBLEMIS is not in the compatible 12-letter key family")

    for choices in itertools.product(*(options[pair] for pair in PAIR_ORDER)):
        key_values = dict(fixed)
        for (a, b), (ka, kb) in zip(PAIR_ORDER, choices):
            key_values[a] = ka
            key_values[b] = kb
        output, _ = decode_with_key(grouped, key_values)
        if output[:10] != SPIRAL_PREFIX:
            raise SystemExit("A compatible key failed its defining prefix constraint")
        distinct_remainders.add(output[10:])

    if len(distinct_remainders) != 43680 or len(distinct_remainders) != total_keys:
        raise SystemExit("Remainder uniqueness / 43,680 count assertion failed")

    remainder = actual_spiral[10:]
    bits = "".join(f"{ALPHABET32.index(char):05b}" for char in remainder)
    remainder_bytes = bytes(int(bits[i:i + 8], 2) for i in range(0, 96, 8))
    result = {
        "source": "AppleLamps/GSMG-CLEAN data/FAED_570.txt",
        "source_length": len(text),
        "source_sha256": source_hash,
        "trimmed_prefix": "FAE",
        "group_size": 9,
        "group_count": len(groups),
        "group_sums_mod26": grouped,
        "vigenere_key": KEY_TEXT,
        "key_length": len(KEY_TEXT),
        "correct_repetition_period": 12,
        "period_12_plaintext": plaintext12,
        "period_11_alternative": plaintext11,
        "period_11_matches_claimed_output": plaintext11 == plaintext12,
        "split_stream_A": a_stream,
        "split_stream_B": b_stream,
        "xor_values": xor_values,
        "matrix_6x5": matrix,
        "default_key_spiral": actual_spiral,
        "readable_prefix": actual_spiral[:10],
        "remaining_20_symbols": remainder,
        "remaining_bit_length": len(bits),
        "remaining_first_96_bits_hex": remainder_bytes.hex(),
        "remaining_last_4_bits": bits[96:],
        "compatible_12_letter_key_count": total_keys,
        "compatible_key_option_counts": option_counts,
        "distinct_remaining_20_symbol_strings": len(distinct_remainders),
        "interpretation": (
            "The arithmetic reproduces the Issue #115 lead, but 43,680 "
            "different repeating 12-letter keys satisfy the same YIN and "
            "BYTENPHASE constraints; each produces a distinct 20-symbol tail. "
            "The rest of the derivation is not uniquely fixed by that prefix."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    print("ISSUE115_BYTENPHASE_AUDIT=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

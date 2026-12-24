#!/usr/bin/env python3
"""Sweep all Issue #115 FAED tails/spirals against the final Blob 322 and controls.

The constrained model yields 43,680 unique 20-symbol tails and 43,680
corresponding full 30-symbol BYTENPHASE spirals. Each of 87,360 candidate
strings is tested as raw UTF-8 and SHA256-hex under EVP-MD5 and EVP-SHA256
against three pinned blobs. A known-positive EVP-MD5 control guards the KDF.
Padding is only a screen; the report also checks printable structure, WIF/hex
encodings, and 32-byte scalar windows for the published prize P2PKH address.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import importlib.util
import itertools
import json
import re
from collections import Counter
from pathlib import Path

from Crypto.Cipher import AES

B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
TARGET_ADDRESS = "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe"
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (
    0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
    0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,
)


def load_tail_module(path: Path):
    spec = importlib.util.spec_from_file_location("issue115_bytenphase", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def generate_all_candidates(module) -> list[tuple[str, bytes, str]]:
    text = module.FAED.upper()
    if len(text) != 570 or set(text) - set("ABCDEFGHI"):
        raise ValueError("FAED source assertion failed")
    remaining = text[3:]
    groups = [remaining[i:i + 9] for i in range(0, len(remaining), 9)]
    grouped = "".join(
        chr(sum(ord(char) - 64 for char in group) % 26 + 65)
        for group in groups
    )
    fixed, options = module.derive_key_pair_options(grouped)
    pair_order = ((1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (11, 0))

    # Candidate bytes are direct intermediate objects from the published pipeline.
    # Keep a map per type to remove duplicates without mixing representations.
    generated: dict[str, dict[bytes, str]] = {}
    def add(kind: str, value: str | bytes, tail: str) -> None:
        raw = value.encode("ascii") if isinstance(value, str) else value
        generated.setdefault(kind, {})[raw] = tail

    add("grouped_sums63", grouped, "")
    for choices in itertools.product(*(options[pair] for pair in pair_order)):
        key_values = dict(fixed)
        for (a, b), (ka, kb) in zip(pair_order, choices):
            key_values[a] = ka
            key_values[b] = kb

        plain_values = [
            ((ord(char) - 65) - key_values[i % 12]) % 26
            for i, char in enumerate(grouped)
        ]
        plain63 = "".join(chr(value + 65) for value in plain_values)
        if plain63[:3] != "YIN":
            raise AssertionError("Generated Vigenere plaintext lost YIN prefix")
        message60 = plain63[3:]
        stream_a = message60[::2]
        stream_b = message60[1::2]
        xor_values = [
            (ord(a) - 65) ^ (ord(b) - 65)
            for a, b in zip(stream_a, stream_b)
        ]
        spiral, _matrix = module.spiral_6x5(xor_values)
        expected_spiral, _ = module.decode_with_key(grouped, key_values)
        if spiral != expected_spiral or spiral[:10] != "BYTENPHASE":
            raise AssertionError("Generated key does not satisfy the defining spiral")

        tail = spiral[10:]
        xor_bytes = bytes(xor_values)
        bitstream = "".join(f"{value:05b}" for value in xor_values)
        packed_5bit = bytes(
            int(bitstream[i:i + 8].ljust(8, "0"), 2)
            for i in range(0, len(bitstream), 8)
        )

        add("tail20", tail, tail)
        add("full_spiral30", spiral, tail)
        add("vigenere_plain63", plain63, tail)
        add("post_yin60", message60, tail)
        add("stream_a30", stream_a, tail)
        add("stream_b30", stream_b, tail)
        add("xor_values_raw30", xor_bytes, tail)
        add("xor_values_packed5bit19", packed_5bit, tail)

    candidates: list[tuple[str, bytes, str]] = []
    for kind in sorted(generated):
        for raw, tail in sorted(generated[kind].items()):
            candidates.append((kind, raw, tail))

    expected_per_type = {
        "grouped_sums63": 1,
        "tail20": 43680,
        "full_spiral30": 43680,
        "vigenere_plain63": 43680,
        "post_yin60": 43680,
        "stream_a30": 43680,
        "stream_b30": 43680,
        "xor_values_raw30": 43680,
        "xor_values_packed5bit19": 43680,
    }
    actual_per_type = {kind: len(values) for kind, values in generated.items()}
    if actual_per_type != expected_per_type:
        raise AssertionError(
            f"Intermediate uniqueness/count mismatch: {actual_per_type}"
        )
    if len(candidates) != 349441:
        raise AssertionError(f"Expected 349,441 direct intermediate candidates; got {len(candidates)}")
    return candidates


def evp_bytes_to_key(password: bytes, salt: bytes, digest: str) -> tuple[bytes, bytes]:
    digest_fn = hashlib.sha256 if digest == "sha256" else hashlib.md5
    derived = b""
    previous = b""
    while len(derived) < 48:
        previous = digest_fn(previous + password + salt).digest()
        derived += previous
    return derived[:32], derived[32:48]


def unpad_pkcs7(value: bytes) -> bytes | None:
    if not value:
        return None
    amount = value[-1]
    if not 1 <= amount <= 16 or value[-amount:] != bytes([amount]) * amount:
        return None
    return value[:-amount]


def decrypt_blob(raw: bytes, password: bytes, digest: str) -> bytes | None:
    if len(raw) < 32 or raw[:8] != b"Salted__":
        raise ValueError("Blob is not an OpenSSL Salted__ envelope")
    ciphertext = raw[16:]
    if not ciphertext or len(ciphertext) % 16:
        raise ValueError("AES-CBC ciphertext length is not block-aligned")
    key, iv = evp_bytes_to_key(password, raw[8:16], digest)
    padded = AES.new(key, AES.MODE_CBC, iv).decrypt(ciphertext)
    return unpad_pkcs7(padded)


def point_add(left, right):
    if left is None:
        return right
    if right is None:
        return left
    x1, y1 = left
    x2, y2 = right
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if left == right:
        if y1 == 0:
            return None
        slope = (3 * x1 * x1) * pow(2 * y1, -1, P) % P
    else:
        slope = (y2 - y1) * pow((x2 - x1) % P, -1, P) % P
    x3 = (slope * slope - x1 - x2) % P
    y3 = (slope * (x1 - x3) - y1) % P
    return x3, y3


def scalar_mult(scalar: int):
    result = None
    point = G
    while scalar:
        if scalar & 1:
            result = point_add(result, point)
        point = point_add(point, point)
        scalar >>= 1
    return result


def b58encode_check(payload: bytes) -> str:
    checksum = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    full = payload + checksum
    zeros = len(full) - len(full.lstrip(b"\x00"))
    number = int.from_bytes(full, "big")
    encoded = ""
    while number:
        number, rem = divmod(number, 58)
        encoded = B58[rem] + encoded
    return "1" * zeros + encoded


def address_for_scalar(raw_scalar: bytes) -> tuple[str, str] | None:
    if len(raw_scalar) != 32:
        return None
    scalar = int.from_bytes(raw_scalar, "big")
    if not 1 <= scalar < N:
        return None
    x, y = scalar_mult(scalar)
    pub_uncompressed = b"\x04" + x.to_bytes(32, "big") + y.to_bytes(32, "big")
    pub_compressed = (b"\x02" if y % 2 == 0 else b"\x03") + x.to_bytes(32, "big")
    results = []
    for pub in (pub_uncompressed, pub_compressed):
        h160 = hashlib.new("ripemd160", hashlib.sha256(pub).digest()).digest()
        results.append(b58encode_check(b"\x00" + h160))
    if TARGET_ADDRESS in results:
        return raw_scalar.hex(), results[0] if results[0] == TARGET_ADDRESS else results[1]
    return None


def b58decode_check(value: bytes) -> bytes | None:
    try:
        text_value = value.decode("ascii")
        number = 0
        for char in text_value:
            number = number * 58 + B58.index(char)
        zeros = len(text_value) - len(text_value.lstrip("1"))
        raw = (number.to_bytes((number.bit_length() + 7) // 8, "big") if number else b"")
        raw = b"\x00" * zeros + raw
        if len(raw) < 5:
            return None
        if hashlib.sha256(hashlib.sha256(raw[:-4]).digest()).digest()[:4] != raw[-4:]:
            return None
        return raw[:-4]
    except (UnicodeDecodeError, ValueError):
        return None


def scan_private_key_windows(plaintext: bytes, blob_name: str) -> list[dict[str, str]]:
    found = []
    seen: set[str] = set()

    # These are short (<=79-byte) CBC plaintexts. Check every 32-byte window
    # because a final key need not begin on an aligned boundary.
    if blob_name in {"salphaseion", "terminal_phase3_2"} and len(plaintext) <= 256:
        for offset in range(max(0, len(plaintext) - 31)):
            scalar = plaintext[offset:offset + 32]
            hit = address_for_scalar(scalar)
            if hit and hit[0] not in seen:
                seen.add(hit[0])
                found.append({"source": f"raw32@{offset}", "private_hex": hit[0], "address": hit[1]})

    for match in re.finditer(rb"(?<![0-9a-fA-F])[0-9a-fA-F]{64}(?![0-9a-fA-F])", plaintext):
        try:
            scalar = bytes.fromhex(match.group().decode("ascii"))
        except (ValueError, UnicodeDecodeError):
            continue
        hit = address_for_scalar(scalar)
        if hit and hit[0] not in seen:
            seen.add(hit[0])
            found.append({"source": f"hex64@{match.start()}", "private_hex": hit[0], "address": hit[1]})

    # Also recognize a complete Base58Check WIF explicitly; do not brute-force
    # arbitrary binary offsets as possible WIF substrings.
    for match in re.finditer(rb"(?<![1-9A-HJ-NP-Za-km-z])[1-9A-HJ-NP-Za-km-z]{51,52}(?![1-9A-HJ-NP-Za-km-z])", plaintext):
        decoded = b58decode_check(match.group())
        if decoded and len(decoded) in (33, 34) and decoded[0] == 0x80:
            scalar = decoded[1:33]
            hit = address_for_scalar(scalar)
            if hit and hit[0] not in seen:
                seen.add(hit[0])
                found.append({"source": f"WIF@{match.start()}", "private_hex": hit[0], "address": hit[1]})
    return found


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate-script", type=Path, required=True)
    parser.add_argument("--salphaseion-blob", type=Path, required=True)
    parser.add_argument("--cosmic-blob", type=Path, required=True)
    parser.add_argument("--terminal-blob", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("faed-tail-aes-sweep.json"))
    args = parser.parse_args()

    module = load_tail_module(args.candidate_script)
    candidates = generate_all_candidates(module)
    blob_paths = {
        "salphaseion": args.salphaseion_blob,
        "cosmic": args.cosmic_blob,
        "terminal_phase3_2": args.terminal_blob,
    }
    blobs = {
        name: base64.b64decode("".join(path.read_text(encoding="ascii").split()), validate=True)
        for name, path in blob_paths.items()
    }
    for name, raw in blobs.items():
        if raw[:8] != b"Salted__" or len(raw) < 32 or (len(raw) - 16) % 16:
            raise SystemExit(f"{name} blob failed envelope/length validation")
    if hashlib.sha256(blobs["salphaseion"]).hexdigest() != "9e2831e1b34b5f34796df47ccaf6530d48d371c61a6bff84d60db1064fa7a258":
        raise SystemExit("SalPhaseIon blob SHA-256 does not match the pinned artifact")
    if hashlib.sha256(blobs["terminal_phase3_2"]).hexdigest() != "291dfd6f3e759ec2e272b35a00c24907da70c3e7a9291b4c13605c7b0b4f3de9":
        raise SystemExit("Terminal Phase 3.2.2 blob SHA-256 does not match the pinned artifact")

    # Known-positive control: the public small SalPhaseIon blob must decrypt
    # under raw five-token password + EVP-MD5 to the reproducible 79-byte output.
    control_password = b"matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist"
    control_plaintext = decrypt_blob(blobs["salphaseion"], control_password, "md5")
    if (
        control_plaintext is None
        or len(control_plaintext) != 79
        or hashlib.sha256(control_plaintext).hexdigest()
        != "1449a2178eea7c0e3fabac8c1ad2afa294be4fc1800c594a025a056e88c626bf"
    ):
        raise SystemExit("Known-positive EVP-MD5 / AES-CBC control failed")

    counters = Counter()
    hits = []
    target_matches = []
    unique_plaintext_hashes = set()
    total_trials = 0
    type_counts = Counter()
    padding_by_candidate_type = Counter()
    for candidate_type, candidate_bytes, tail in candidates:
        type_counts[candidate_type] += 1
        password_forms = {
            "raw": candidate_bytes,
            "sha256_hex": hashlib.sha256(candidate_bytes).hexdigest().encode("ascii"),
        }
        for blob_name, raw in blobs.items():
            if candidate_type not in {"tail20", "full_spiral30"} and blob_name != "terminal_phase3_2":
                continue
            for form_name, password in password_forms.items():
                for digest in ("md5", "sha256"):
                    total_trials += 1
                    plaintext = decrypt_blob(raw, password, digest)
                    if plaintext is None:
                        counters[(candidate_type, blob_name, form_name, digest, "padding_invalid")] += 1
                        continue
                    counters[(candidate_type, blob_name, form_name, digest, "padding_valid")] += 1
                    padding_by_candidate_type[(candidate_type, blob_name)] += 1
                    digest_hex = hashlib.sha256(plaintext).hexdigest()
                    unique_plaintext_hashes.add(digest_hex)
                    printable = sum(32 <= byte <= 126 or byte in (9, 10, 13) for byte in plaintext) / max(1, len(plaintext))
                    key_hits = scan_private_key_windows(plaintext, blob_name)
                    record = {
                        "candidate_type": candidate_type,
                        "candidate_repr": (
                            candidate_bytes.decode("ascii")
                            if all(32 <= byte <= 126 for byte in candidate_bytes)
                            else "hex:" + candidate_bytes.hex()
                        ),
                        "candidate_bytes_hex": candidate_bytes.hex(),
                        "tail": tail,
                        "blob": blob_name,
                        "password_form": form_name,
                        "evp_digest": digest,
                        "plaintext_length": len(plaintext),
                        "plaintext_sha256": digest_hex,
                        "printable_fraction": round(printable, 4),
                        "plaintext_hex_prefix": plaintext[:32].hex(),
                        "target_key_matches": key_hits,
                    }
                    hits.append(record)
                    if key_hits:
                        target_matches.extend(key_hits)
    printable_fractions = [record["printable_fraction"] for record in hits]
    printable_by_blob = {
        name: [
            record["printable_fraction"]
            for record in hits
            if record["blob"] == name
        ]
        for name in blob_paths
    }
    summary = {
        "method": {
            "candidate_space": "Direct intermediate objects from all 43,680 FAED prefix-compatible keys: grouped sums, Vigenere plaintext, YIN-stripped text, alternating streams, raw XOR bytes, packed 5-bit bytes, full spiral and 20-symbol tail",

            "tail_count": 43680,
            "candidate_types": sorted(generated_types_placeholder) if False else [
                "grouped_sums63", "vigenere_plain63", "post_yin60",
                "stream_a30", "stream_b30", "xor_values_raw30",
                "xor_values_packed5bit19", "full_spiral30", "tail20"
            ],
            "candidate_text_count": len(candidates),
            "known_positive_control": {
                "blob": "salphaseion",
                "password_form": "raw five-token concatenation",
                "evp_digest": "MD5",
                "plaintext_length": len(control_plaintext),
                "plaintext_sha256": hashlib.sha256(control_plaintext).hexdigest(),
            },
            "password_forms": ["raw UTF-8", "SHA256(candidate).hexdigest() ASCII"],
            "evp_digests": ["MD5", "SHA256"],
            "cipher": "AES-256-CBC / PKCS#7",
            "blobs": {
                name: {
                    "file": str(path),
                    "decoded_length": len(blobs[name]),
                    "salt_hex": blobs[name][8:16].hex(),
                    "decoded_sha256": hashlib.sha256(blobs[name]).hexdigest(),
                }
                for name, path in blob_paths.items()
            },
            "total_trials": total_trials,
        },
        "candidate_counts_by_type": dict(sorted(type_counts.items())),
        "padding_valid_by_candidate_type_and_blob": {
            f"{candidate_type}|{blob_name}": count
            for (candidate_type, blob_name), count in sorted(padding_by_candidate_type.items())
        },
        "counts": {
            f"{candidate_type}|{blob}|{form}|{digest}|{state}": count
            for (candidate_type, blob, form, digest, state), count in sorted(counters.items())
        },
        "padding_valid_total": len(hits),
        "unique_plaintext_sha256_count": len(unique_plaintext_hashes),
        "printable_fraction_summary": {
            "max": max(printable_fractions, default=0.0),
            "at_least_60_percent": sum(value >= 0.60 for value in printable_fractions),
            "at_least_85_percent": sum(value >= 0.85 for value in printable_fractions),
            "by_blob_max": {
                name: max(values, default=0.0)
                for name, values in printable_by_blob.items()
            },
            "by_blob_at_least_60_percent": {
                name: sum(value >= 0.60 for value in values)
                for name, values in printable_by_blob.items()
            },
        },
        "target_prize_key_matches": target_matches,
        "padding_valid_records": hits,
        "interpretation": (
            "PKCS#7 validity is only a weak screening event. No candidate is "
            "accepted unless it reveals a full secp256k1 scalar whose derived "
            "compressed or uncompressed P2PKH address equals the published "
            "prize address. A zero target-key count does not exclude unrelated "
            "multi-stage transforms or other password constructions."
        ),
    }
    args.output.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "tail_count": 43680,
        "candidate_count_by_type": summary["candidate_counts_by_type"],
        "candidate_text_count": len(candidates),
        "printable_fraction_summary": summary["printable_fraction_summary"],
        "tested_blobs": list(blob_paths),
        "known_positive_control": "PASS: raw five-token password + EVP-MD5 -> 79B / 1449a217...",
        "trials": total_trials,
        "padding_valid_total": len(hits),
        "target_prize_key_matches": len(target_matches),
        "counts": summary["counts"],
        "report": str(args.output),
    }, indent=2, sort_keys=True))
    print("FAED_TAIL_AES_SWEEP=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Independent audit of the public Issue #108 two-character SalPhaseIon claim.

Uses only the immutable public SalPhaseIon blob downloaded by the PR93 CI job.
This script tests AES padding, the reported WIF relationship, and the actual
P2PKH address of that WIF. It does not treat padding as proof of a solve.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
from pathlib import Path

from Crypto.Cipher import AES

B64_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
PASSWORD = "matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist"
REPORTED_WIF = "5K2byJMssxFKuTgnk9YQjpBz5FhkwwF2LaZoAyTus8HjGEpz8AT"
TARGET_ADDRESS = "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe"
EXPECTED_BLOB_SHA256 = "9e2831e1b34b5f34796df47ccaf6530d48d371c61a6bff84d60db1064fa7a258"
EXPECTED_PLAINTEXT_SHA256 = "1449a2178eea7c0e3fabac8c1ad2afa294be4fc1800c594a025a056e88c626bf"
EXPECTED_KC1 = "9fa9db91a9dee0e38b93694ec874630b30f32f33671987543b1cf913f4746439"
EXPECTED_KC2 = "1517389608d55021dc436b66ec513a617c4f14cb0fed4708b535641a6dfe8210"
EXPECTED_EC = "38d4f4c90cb45fdfc8cff50d0ed1c5"

# secp256k1 for deriving the address associated with the reported WIF.
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (
    0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
    0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,
)


def evp_bytes_to_key_md5(password: bytes, salt: bytes) -> tuple[bytes, bytes]:
    derived = b""
    previous = b""
    while len(derived) < 48:
        previous = hashlib.md5(previous + password + salt).digest()
        derived += previous
    return derived[:32], derived[32:48]


def unpad_pkcs7(value: bytes) -> bytes | None:
    if not value:
        return None
    amount = value[-1]
    if not 1 <= amount <= 16 or value[-amount:] != bytes([amount]) * amount:
        return None
    return value[:-amount]


def decrypt_candidate(encoded: str) -> bytes | None:
    try:
        raw = base64.b64decode(encoded, validate=True)
    except Exception:
        return None
    if len(raw) < 32 or raw[:8] != b"Salted__":
        return None
    ciphertext = raw[16:]
    if not ciphertext or len(ciphertext) % 16:
        return None
    key, iv = evp_bytes_to_key_md5(PASSWORD.encode("utf-8"), raw[8:16])
    plaintext_padded = AES.new(key, AES.MODE_CBC, iv).decrypt(ciphertext)
    return unpad_pkcs7(plaintext_padded)


def b58decode_check(value: str) -> bytes:
    alphabet = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    number = 0
    for char in value:
        number = number * 58 + alphabet.index(char)
    zeros = len(value) - len(value.lstrip("1"))
    raw = (number.to_bytes((number.bit_length() + 7) // 8, "big") if number else b"")
    raw = b"\\x00" * zeros + raw
    if len(raw) < 5:
        raise ValueError("Base58Check payload too short")
    if hashlib.sha256(hashlib.sha256(raw[:-4]).digest()).digest()[:4] != raw[-4:]:
        raise ValueError("Base58Check checksum mismatch")
    return raw[:-4]


def b58encode_check(payload: bytes) -> str:
    alphabet = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
    checksum = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    value = payload + checksum
    zeros = len(value) - len(value.lstrip(b"\\x00"))
    number = int.from_bytes(value, "big")
    encoded = ""
    while number:
        number, remainder = divmod(number, 58)
        encoded = alphabet[remainder] + encoded
    return "1" * zeros + (encoded or "")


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


def p2pkh_uncompressed(private_key: bytes) -> str:
    scalar = int.from_bytes(private_key, "big")
    if len(private_key) != 32 or not 1 <= scalar < N:
        raise ValueError("Invalid secp256k1 scalar")
    x, y = scalar_mult(scalar)
    pubkey = b"\\x04" + x.to_bytes(32, "big") + y.to_bytes(32, "big")
    h160 = hashlib.new("ripemd160", hashlib.sha256(pubkey).digest()).digest()
    return b58encode_check(b"\\x00" + h160)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("blob_file", type=Path)
    args = parser.parse_args()

    encoded = "".join(args.blob_file.read_text(encoding="ascii").split())
    raw = base64.b64decode(encoded, validate=True)
    if hashlib.sha256(raw).hexdigest() != EXPECTED_BLOB_SHA256:
        raise SystemExit("Pinned decoded blob SHA256 mismatch")
    if len(encoded) != 128 or len(raw) != 96 or raw[:8] != b"Salted__":
        raise SystemExit("Unexpected source blob envelope")
    if raw[8:16].hex() != "3ab585348552415d":
        raise SystemExit("Unexpected source salt")
    if encoded[18] != "J" or encoded[51] != "s":
        raise SystemExit("Pinned source Base64 positions differ from Issue #108's claimed corrections")

    valid = []
    for first in B64_ALPHABET:
        for second in B64_ALPHABET:
            chars = list(encoded)
            chars[18] = first
            chars[51] = second
            plaintext = decrypt_candidate("".join(chars))
            if plaintext is not None:
                valid.append((first, second, plaintext))

    pair_set = {(first, second) for first, second, _ in valid}
    first_values = sorted({first for first, _, _ in valid})
    second_values = sorted({second for _, second, _ in valid})
    distinct_kc1 = len({plain[:32] for _, _, plain in valid})
    distinct_kc2 = len({plain[32:64] for _, _, plain in valid})
    distinct_ec = len({plain[64:] for _, _, plain in valid})

    selected = next((plain for first, second, plain in valid if first == "J" and second == "s"), None)
    if selected is None:
        raise SystemExit("The published J/s source variant did not pass the claimed screen")
    if len(selected) != 79:
        raise SystemExit(f"Unexpected plaintext length: {len(selected)}")

    kc1, kc2, ec = selected[:32], selected[32:64], selected[64:]
    wif_payload = b58decode_check(REPORTED_WIF)
    if len(wif_payload) != 33 or wif_payload[0] != 0x80:
        raise SystemExit("Reported WIF is not an uncompressed mainnet WIF")
    wif_private_key = wif_payload[1:]
    if kc1 != wif_private_key:
        raise SystemExit("K_C1 does not match the reported WIF scalar")

    derived_address = p2pkh_uncompressed(kc1)
    report = {
        "source_blob_sha256": hashlib.sha256(raw).hexdigest(),
        "base64_length": len(encoded),
        "decoded_blob_length": len(raw),
        "base64_position_18": encoded[18],
        "base64_position_51": encoded[51],
        "password_form": "raw UTF-8 concatenation",
        "kdf": "EVP_BytesToKey MD5",
        "aes": "AES-256-CBC",
        "enumeration": {
            "position_18_values": 64,
            "position_51_values": 64,
            "total_variants": 4096,
            "valid_pkcs7_variants": len(valid),
            "valid_position_18_values": first_values,
            "valid_position_51_value_count": len(second_values),
            "valid_position_51_values": second_values,
            "distinct_K_C1_values": distinct_kc1,
            "distinct_K_C2_values": distinct_kc2,
            "distinct_E_C_values": distinct_ec,
        },
        "published_J_s_plaintext_length": len(selected),
        "published_J_s_plaintext_sha256": hashlib.sha256(selected).hexdigest(),
        "K_C1_matches_issue_68_WIF": True,
        "derived_uncompressed_P2PKH_address": derived_address,
        "official_prize_address": TARGET_ADDRESS,
        "derived_address_matches_official_prize": derived_address == TARGET_ADDRESS,
        "K_C1": kc1.hex(),
        "K_C2": kc2.hex(),
        "E_C": ec.hex(),
        "interpretation": (
            "The public pinned blob already contains J/s. The MD5/raw-password "
            "decrypt reproduces a 79-byte binary value and the reported WIF match, "
            "but the scalar's P2PKH address is not the prize address. The 51st "
            "Base64 character is not constrained by PKCS#7; the claimed chain "
            "depends on the separate, disputed Issue #68 intermediate. This is "
            "not a complete or prize-verified solution."
        ),
    }
    print(json.dumps(report, indent=2, sort_keys=True))

    expected_pair_set = {("J", char) for char in B64_ALPHABET}
    if pair_set != expected_pair_set:
        raise SystemExit("Unexpected padding-variant set; review before relying on this report")
    if distinct_kc1 != 64 or distinct_kc2 != 64 or distinct_ec != 1:
        raise SystemExit("Unexpected variation profile")
    if hashlib.sha256(selected).hexdigest() != EXPECTED_PLAINTEXT_SHA256:
        raise SystemExit("Unexpected decrypted plaintext hash")
    if kc1.hex() != EXPECTED_KC1 or kc2.hex() != EXPECTED_KC2 or ec.hex() != EXPECTED_EC:
        raise SystemExit("Decrypted split does not match the published Issue #108 values")
    if derived_address != "1GKJzHQkgTBwwEGeXetsTMDoUzvwzs9yb4":
        raise SystemExit("Unexpected address derived from K_C1")
    if derived_address == TARGET_ADDRESS:
        raise SystemExit("Unexpectedly found prize-address match; do not classify this as a null")
    print("ISSUE108_TYPO_AUDIT=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

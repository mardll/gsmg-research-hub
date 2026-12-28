#!/usr/bin/env python3
"""Independent cryptographic verification of the nonce-position probe outputs.

This does not import btc.py. It independently implements BIP39, PBKDF2,
BIP32 private derivation, secp256k1 public-key creation (OpenSSL via
cryptography), HASH160 and Base58Check.
"""
from __future__ import annotations

import hashlib
import hmac
import json
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric import ec

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
WORDS = (HERE / "bip39_english.txt").read_text(encoding="utf-8").split()
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
H = 0x80000000
B58 = b"123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
LIVE = "14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W"
OLD = "1EFojcAo2vbhRGCGCa7q8Wwvzss28mhQYC"
STAGE1_MD5 = "9dd2efb9bc976c2095bd534d7b8d431c"
STAGE1_ADDR = "19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN"


def mnemonic(entropy: bytes) -> str:
    if len(entropy) != 16:
        raise ValueError("Expected 128-bit entropy")
    checksum = hashlib.sha256(entropy).digest()[0] >> 4
    value = (int.from_bytes(entropy, "big") << 4) | checksum
    return " ".join(WORDS[(value >> (11 * (11 - i))) & 0x7FF] for i in range(12))


def seed_from_mnemonic(words: str) -> bytes:
    return hashlib.pbkdf2_hmac(
        "sha512", words.encode(), b"mnemonic", 2048, 64
    )


def child(parent: int, chain: bytes, index: int) -> tuple[int, bytes]:
    if index >= H:
        data = b"\x00" + parent.to_bytes(32, "big") + index.to_bytes(4, "big")
    else:
        pub = ec.derive_private_key(parent, ec.SECP256K1()).public_key().public_numbers()
        data = (b"\x02" if pub.y % 2 == 0 else b"\x03")
        data += pub.x.to_bytes(32, "big") + index.to_bytes(4, "big")
    digest = hmac.new(chain, data, hashlib.sha512).digest()
    key = (int.from_bytes(digest[:32], "big") + parent) % N
    if key == 0:
        raise ValueError("Invalid BIP32 child")
    return key, digest[32:]


def address_from_md5(digest_hex: str) -> str:
    words = mnemonic(bytes.fromhex(digest_hex))
    seed = seed_from_mnemonic(words)
    master = hmac.new(b"Bitcoin seed", seed, hashlib.sha512).digest()
    key, chain = int.from_bytes(master[:32], "big"), master[32:]
    for index in (44 + H, H, H, 0, 0):
        key, chain = child(key, chain, index)
    pub = ec.derive_private_key(key, ec.SECP256K1()).public_key().public_numbers()
    compressed = (b"\x02" if pub.y % 2 == 0 else b"\x03") + pub.x.to_bytes(32, "big")
    h160 = hashlib.new("ripemd160", hashlib.sha256(compressed).digest()).digest()
    payload = b"\x00" + h160
    check = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    num = int.from_bytes(payload + check, "big")
    out = bytearray()
    while num:
        num, rem = divmod(num, 58)
        out.append(B58[rem])
    for byte in payload:
        if byte == 0:
            out.append(B58[0])
        else:
            break
    return out[::-1].decode("ascii")


def main() -> int:
    result_file = ROOT / "aoi_rbb_nonce_position_results.json"
    data = json.loads(result_file.read_text(encoding="utf-8"))
    assert len(WORDS) == 2048
    assert address_from_md5(STAGE1_MD5) == STAGE1_ADDR

    total = mismatches = hits = 0
    for hypothesis, details in data["hypotheses"].items():
        for serialization, entry in details["serializations"].items():
            total += 1
            actual = address_from_md5(entry["md5"])
            if actual != entry["address_index_0"]:
                mismatches += 1
            if actual in (LIVE, OLD):
                hits += 1
    assert mismatches == 0, f"{mismatches} independent address mismatches"
    assert hits == 0, f"{hits} unexpected target hits"
    assert data["hits"] == []

    summary = {
        "status": "INDEPENDENT_PASS_NO_HIT",
        "implementation": "cryptography/OpenSSL secp256k1 + independent BIP39/BIP32/P2PKH",
        "stage1_vector": "PASS",
        "wordlist_words": len(WORDS),
        "independent_independently_recomputed_derivations": total,
        "address_mismatches": mismatches,
        "target_hits": hits,
        "targets": [LIVE, OLD],
    }
    out = ROOT / "aoi_rbb_nonce_position_independent.json"
    out.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

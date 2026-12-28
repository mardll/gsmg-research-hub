#!/usr/bin/env python3
"""Independent BIP39/BIP32/BIP44/P2PKH verifier using OpenSSL secp256k1.

This intentionally does not import btc.py. It uses cryptography's EC
implementation and separately implements mnemonic and hierarchical derivation.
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
HARDENED = 0x80000000
B58 = b"123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
TARGETS = {
    "14zMkTgaVXJcxdh4JdWi29MLRR44iUSG9W",
    "1EFojcAo2vbhRGCGCa7q8Wwvzss28mhQYC",
}
STAGE1_MD5 = "9dd2efb9bc976c2095bd534d7b8d431c"
STAGE1_ADDRESS = "19TbyN5KCg1Lg7qHwezifsLVcdSa2Rj5KN"


def mnemonic_from_entropy(entropy: bytes) -> str:
    if len(entropy) != 16:
        raise ValueError("This calibration expects 128-bit entropy")
    checksum = hashlib.sha256(entropy).digest()[0] >> 4
    bits = (int.from_bytes(entropy, "big") << 4) | checksum
    indices = [(bits >> (11 * (11 - i))) & 0x7FF for i in range(12)]
    return " ".join(WORDS[i] for i in indices)


def bip39_seed(mnemonic: str, passphrase: str = "") -> bytes:
    salt = ("mnemonic" + passphrase).encode("utf-8")
    return hashlib.pbkdf2_hmac("sha512", mnemonic.encode("utf-8"), salt, 2048, 64)


def child_private(parent_key: int, chain_code: bytes, child_index: int) -> tuple[int, bytes]:
    if child_index >= HARDENED:
        data = b"\x00" + parent_key.to_bytes(32, "big") + child_index.to_bytes(4, "big")
    else:
        public = ec.derive_private_key(parent_key, ec.SECP256K1()).public_key().public_numbers()
        prefix = b"\x02" if public.y % 2 == 0 else b"\x03"
        data = prefix + public.x.to_bytes(32, "big") + child_index.to_bytes(4, "big")
    digest = hmac.new(chain_code, data, hashlib.sha512).digest()
    key = (int.from_bytes(digest[:32], "big") + parent_key) % N
    if key == 0:
        raise ValueError("Invalid BIP32 child key")
    return key, digest[32:]


def derive_private(entropy_md5: str, index: int = 0) -> int:
    entropy = bytes.fromhex(entropy_md5)
    mnemonic = mnemonic_from_entropy(entropy)
    seed = bip39_seed(mnemonic)
    master = hmac.new(b"Bitcoin seed", seed, hashlib.sha512).digest()
    key, chain = int.from_bytes(master[:32], "big"), master[32:]
    path = (44 + HARDENED, HARDENED, HARDENED, 0, index)
    for child_index in path:
        key, chain = child_private(key, chain, child_index)
    return key


def address_from_md5(entropy_md5: str, index: int = 0) -> str:
    private = derive_private(entropy_md5, index)
    public = ec.derive_private_key(private, ec.SECP256K1()).public_key().public_numbers()
    compressed = (b"\x02" if public.y % 2 == 0 else b"\x03") + public.x.to_bytes(32, "big")
    sha = hashlib.sha256(compressed).digest()
    ripe = hashlib.new("ripemd160", sha).digest()
    payload = b"\x00" + ripe
    checksum = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    number = int.from_bytes(payload + checksum, "big")
    out = bytearray()
    while number:
        number, rem = divmod(number, 58)
        out.append(B58[rem])
    for byte in payload:
        if byte == 0:
            out.append(B58[0])
        else:
            break
    return out[::-1].decode("ascii")


def main() -> int:
    results_path = ROOT / "aoi_rbb_probe_results.json"
    result = json.loads(results_path.read_text(encoding="utf-8"))
    assert len(WORDS) == 2048, len(WORDS)
    assert address_from_md5(STAGE1_MD5, 0) == STAGE1_ADDRESS

    verified = 0
    mismatches = []
    hits = []
    for hypothesis, details in result["hypotheses"].items():
        for serialization, fields in details["serializations"].items():
            expected = fields["address_index_0"]
            actual = address_from_md5(fields["md5"], 0)
            verified += 1
            if actual != expected:
                mismatches.append({
                    "hypothesis": hypothesis,
                    "serialization": serialization,
                    "expected": expected,
                    "actual": actual,
                    "md5": fields["md5"],
                })
            if actual in TARGETS:
                hits.append({
                    "hypothesis": hypothesis,
                    "serialization": serialization,
                    "address": actual,
                    "md5": fields["md5"],
                })

    assert not mismatches, json.dumps(mismatches, indent=2)
    assert not hits, json.dumps(hits, indent=2)
    assert result["hits"] == []
    print(json.dumps({
        "status": "INDEPENDENT_PASS_NO_HIT",
        "implementation": "cryptography/OpenSSL secp256k1 + independent BIP39/BIP32/P2PKH",
        "wordlist_words": len(WORDS),
        "stage1_vector": "PASS",
        "candidate_derivations_independently_recomputed": verified,
        "mismatches": len(mismatches),
        "target_hits": len(hits),
        "targets": sorted(TARGETS),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Independent BIP39/BIP32/P2PKH verifier using cryptography/OpenSSL.

Does not import btc.py. Recomputes every candidate address and checks the
published Stage-One vector before accepting any negative result.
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
        raise ValueError("This verifier expects 128-bit MD5 entropy")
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
    mnemonic = mnemonic_from_entropy(bytes.fromhex(entropy_md5))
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
    hashed = hashlib.new("ripemd160", hashlib.sha256(compressed).digest()).digest()
    payload = b"\x00" + hashed
    checksum = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    number = int.from_bytes(payload + checksum, "big")
    out = bytearray()
    while number:
        number, remainder = divmod(number, 58)
        out.append(B58[remainder])
    for byte in payload:
        if byte == 0:
            out.append(B58[0])
        else:
            break
    return out[::-1].decode("ascii")


def verify_result(path: Path) -> tuple[int, list, list]:
    result = json.loads(path.read_text(encoding="utf-8"))
    verified = 0
    mismatches = []
    hits = []
    for hypothesis, details in result["hypotheses"].items():
        for serialization, fields in details["serializations"].items():
            expected_by_index = fields.get("addresses_by_index")
            if not expected_by_index:
                raise AssertionError(
                    f"{path.name}/{hypothesis}/{serialization} lacks the required 0-5 index matrix"
                )
            for index_text, expected in expected_by_index.items():
                index = int(index_text)
                actual = address_from_md5(fields["md5"], index)
                verified += 1
                if actual != expected:
                    mismatches.append({
                        "file": path.name,
                        "hypothesis": hypothesis,
                        "serialization": serialization,
                        "index": index,
                        "expected": expected,
                        "actual": actual,
                        "md5": fields["md5"],
                    })
                if actual in TARGETS:
                    hits.append({
                        "file": path.name,
                        "hypothesis": hypothesis,
                        "serialization": serialization,
                        "index": index,
                        "address": actual,
                        "md5": fields["md5"],
                    })
    if result.get("hits") != []:
        hits.extend(result["hits"])
    return verified, mismatches, hits


def main() -> int:
    assert len(WORDS) == 2048, len(WORDS)
    assert address_from_md5(STAGE1_MD5, 0) == STAGE1_ADDRESS

    files = [
        ROOT / "aoi_rbb_probe_results.json",
        ROOT / "aoi_rbb_case_code_results.json",
        ROOT / "aoi_rbb_per_paragraph_results.json",
        ROOT / "aoi_rbb_per_sentence_results.json",
        ROOT / "aoi_rbb_tail_word_results.json",
        ROOT / "aoi_rbb_section_end_results.json",
        ROOT / "aoi_rbb_thinksmn_results.json",
        ROOT / "aoi_rbb_nonce_identity_results.json",
    ]
    missing = [str(path) for path in files if not path.is_file()]
    assert not missing, f"Required candidate result files missing: {missing}"
    total = 0
    mismatches = []
    hits = []
    per_file = {}
    for path in files:
        count, bad, found = verify_result(path)
        per_file[path.name] = count
        total += count
        mismatches.extend(bad)
        hits.extend(found)

    assert not mismatches, json.dumps(mismatches, indent=2)
    assert not hits, json.dumps(hits, indent=2)
    print(json.dumps({
        "status": "INDEPENDENT_PASS_NO_HIT",
        "implementation": "separate cryptography/OpenSSL secp256k1 + BIP39/BIP32/P2PKH",
        "wordlist_words": len(WORDS),
        "stage1_vector": "PASS",
        "candidate_derivations_independently_recomputed": total,
        "derivations_by_file": per_file,
        "address_mismatches": len(mismatches),
        "target_hits": len(hits),
        "targets": sorted(TARGETS),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

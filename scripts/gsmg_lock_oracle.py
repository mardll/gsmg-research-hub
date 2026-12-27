#!/usr/bin/env python3
"""gsmg_lock_oracle.py -- port murni-Python dari tools/oracle.py milik repo
floflo777/open-crypto-puzzles (folder 1-big-prizes/gsmg-io-5btc-puzzle), untuk puzzle
GSMG.io (1.2563451 BTC, escrow 1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe).

KENAPA DIPORT (bukan dipakai langsung): oracle.py asli butuh 3 paket pip
(pycryptodome, ecdsa, base58) yang TIDAK bisa dipasang di sandbox ini (pypi.org
diblokir oleh proxy sandbox -- cek `pip install` di sesi ini, gagal resolve DNS).
Jadi semua logikanya ditulis ulang 1:1 pakai:
  - paket `cryptography` (SUDAH terpasang di sandbox ini) utk AES-256-CBC
  - kode EC murni-Python (scalar_mult cepat + base58check + hash160) yang SAMA PERSIS
    dgn yang dipakai & sudah diverifikasi di bnw_solver.py sesi ini

Target: menguji kandidat jawaban X terhadap blob AES yang dipublikasikan di halaman
SalPhaseIon (lock ke-2 di README repo, "80-byte lock"). password = sha256(X).hexdigest(),
dekripsi dgn EVP_BytesToKey (coba digest sha256 ATAU md5 -- puzzle ini pakai keduanya di
blob berbeda), lalu 4 cara baca plaintext jadi kunci privat 32-byte, turunkan alamat
P2PKH uncompressed, bandingkan ke alamat escrow.

PENTING -- transparansi riset: puzzle ini sudah diteliti SANGAT dalam oleh komunitas
sejak 2019 (lihat README & analysis/tested.md di repo): >11.000 password sudah diuji ke
lock ini dgn 40 cara baca berbeda, 0 match. Jangan anggap script ini "baru" -- ini cuma
PORT dari oracle yg sudah ada, supaya bisa jalan di sandbox ini & di Mac kamu tanpa pip.
Kalau mau coba kandidat password BARU, tempatkan di wordlist lalu jalankan --stdin.

Cara pakai:
  python3 gsmg_lock_oracle.py --selftest
  python3 gsmg_lock_oracle.py "kandidat jawaban"
  python3 gsmg_lock_oracle.py --stdin < wordlist.txt
"""
import argparse
import base64
import hashlib
import io
import sys

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# ----------------------------- secp256k1 (sama persis dgn bnw_solver.py, sudah
# diverifikasi di sana thd implementasi affine lambat + uji on-curve + kasus tepi) ---
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8


def _inv(a, m):
    return pow(a, m - 2, m)


def _jac_double(X1, Y1, Z1):
    if Y1 == 0:
        return (0, 0, 0)
    A = (X1 * X1) % P
    B = (Y1 * Y1) % P
    C = (B * B) % P
    D = (2 * (((X1 + B) % P) * (X1 + B) % P - A - C)) % P
    E = (3 * A) % P
    F = (E * E) % P
    X3 = (F - 2 * D) % P
    Y3 = (E * (D - X3) - 8 * C) % P
    Z3 = (2 * Y1 * Z1) % P
    return (X3, Y3, Z3)


def _jac_add_mixed(X1, Y1, Z1, X2, Y2):
    if Z1 == 0:
        return (X2, Y2, 1)
    Z1Z1 = (Z1 * Z1) % P
    U2 = (X2 * Z1Z1) % P
    S2 = (Y2 * Z1 * Z1Z1) % P
    H = (U2 - X1) % P
    if H == 0:
        r = (S2 - Y1) % P
        if r == 0:
            return _jac_double(X1, Y1, Z1)
        return (0, 0, 0)
    HH = (H * H) % P
    I = (4 * HH) % P
    J = (H * I) % P
    r = (2 * (S2 - Y1)) % P
    V = (X1 * I) % P
    X3 = (r * r - J - 2 * V) % P
    Y3 = (r * (V - X3) - 2 * Y1 * J) % P
    Z3 = (((Z1 + H) % P) * ((Z1 + H) % P) % P - Z1Z1 - HH) % P
    return (X3, Y3, Z3)


def _jac_to_affine(X, Y, Z):
    if Z == 0:
        return None
    zinv = _inv(Z, P)
    zinv2 = (zinv * zinv) % P
    zinv3 = (zinv2 * zinv) % P
    return ((X * zinv2) % P, (Y * zinv3) % P)


def _build_g_table():
    table = []
    gx, gy, gz = Gx, Gy, 1
    for _ in range(260):
        table.append(_jac_to_affine(gx, gy, gz))
        gx, gy, gz = _jac_double(gx, gy, gz)
    return table


_G_TABLE = _build_g_table()


def scalar_mult(k):
    k %= N
    if k == 0:
        return None
    X, Y, Z = 0, 0, 0
    i = 0
    while k:
        if k & 1:
            px, py = _G_TABLE[i]
            X, Y, Z = _jac_add_mixed(X, Y, Z, px, py)
        k >>= 1
        i += 1
    return _jac_to_affine(X, Y, Z)


def ripemd160(data):
    try:
        h = hashlib.new("ripemd160")
        h.update(data)
        return h.digest()
    except (ValueError, TypeError):
        raise RuntimeError(
            "hashlib tidak punya ripemd160 di environment ini -- "
            "tempel ripemd160_py dari bnw_solver.py kalau perlu."
        )


def hash160(data: bytes) -> bytes:
    return ripemd160(hashlib.sha256(data).digest())


B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def base58check(payload: bytes) -> str:
    chk = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    full = payload + chk
    n = int.from_bytes(full, "big")
    out = ""
    while n:
        n, r = divmod(n, 58)
        out = B58[r] + out
    pad = 0
    for b in full:
        if b == 0:
            pad += 1
        else:
            break
    return "1" * pad + out


def wif_uncompressed(priv_bytes: bytes) -> str:
    return base58check(b"\x80" + priv_bytes)


def priv_to_address_uncompressed(priv_bytes: bytes):
    # A 32-byte secp256k1 private key must be in [1, N-1]. Do not reduce
    # out-of-range byte strings modulo N: the upstream ecdsa oracle rejects them.
    if len(priv_bytes) != 32:
        return None, None
    k = int.from_bytes(priv_bytes, "big")
    if not 1 <= k < N:
        return None, None
    pt = scalar_mult(k)
    if pt is None:
        return None, None
    x, y = pt
    pub = b"\x04" + x.to_bytes(32, "big") + y.to_bytes(32, "big")
    addr = base58check(b"\x00" + hash160(pub))
    return addr, pub.hex()


# ----------------------------- blob & target (disalin persis dari oracle.py asli) ---
BLOB_B64 = (
    "U2FsdGVkX186tYU0hVJBXXUnBUO7C0+X4KUWnWkCvoZSxbRD3wNsGWVHefvdrd9z"
    "QvX0t8v3jPB4okpspxebRi6sE1BMl5HI8Rku+KejUqTvdWOX6nQjSpepXwGuN/jJ"
)
TARGET_ADDRESS = "1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe"
KNOWN_PUBKEY_HEX = (
    "04f4d1bbd91e65e2a019566a17574e97dae908b784b388891848007e4f55d5a464"
    "9c73d25fc5ed8fd7227cab0be4e576c0c6404db5aa546286563e4be12bf33559"
)
PHASE2_BLOB_B64 = (
    "U2FsdGVkX18GKGYS1D7X7VjxWz6uUyPFszr8dVvtOIrJqioWHgT69JJnzJGDVOvF"
    "QYWh5BEZxFPXmMq1cbyy3dVVDgLhF050xlDy2J5grtKw9jUOO4oFNRgoD+1dlukX"
    "pd8ccg++kkXgE9mGBP6lQbukDiSjY4mnR2Mv6ydIncrRqacQNVEmEgM4fGTi1ANz"
    "nHsGn7mP+P3UyrJCRbuFmpZJc4CNdPj6YuxwR4HkHkqcfxh0L5CaEu4VbY70+fmk"
    "qgZQyMJqiUlaV9KC4UPuRVj0r7MYbVRazkhsjeIcogmdJGEeBwD47lEB7X9PNKWm"
    "ojTvRZg6R+sZzRZE26VLaF+s9cpTo4Y8PZUxKvQ86HXC8QIavUgDfw7HxIxkTatv"
    "CW2yq3ZOXl5naR6oSNxdX9alyhTzB+/2623oGdlWev5Oo8xHJqUi7QjVP+mNC8BA"
    "+Cg0DJwcOFGO5K7g8Rm06+sLogwntdIgTo70X3FegAtipHboeUNKefiAguvkDoIf"
    "8iMPc+83PygvlZPDNQCOKugwDEUimhHwQrMsmalRNoFEQEb+ZIC+na15cPoRAlOD"
    "NJfXIJ96ihAy9wWis39mQW6JFqZmUags4xoP3lJ35bCrXsNOPFZ4WH+f4YC/Ov8C"
    "QW5bjtxno8GG4b/wBWevhcRVMK6KmRJj8NBCssnrlz0sQ70rMNkiN2wiSPcwX3Ad"
    "JgLs8vQAUM59x9fkKFFzD4+Sc1sJztUTB7CMGGfpZOA8W33VZnEdmGcoaHlDsR8G"
    "vAkZ+jg+QJs9ZNHqWE1+1zgm/6NsWWgWH8OI2PPCfXHxDbfDk8uD/Zibr/yjSKvu"
    "Sb8OecflOT2hw37WL49uADgeWgnp2bzkfGIq7EYS7OImjZZwY5h4sfcPfhvQ9kOV"
)
PHASE2_MARKER = b"keymakers"


def evp_bytes_to_key(password: bytes, salt: bytes, key_len: int, iv_len: int, digest: str = "sha256"):
    H = hashlib.sha256 if digest == "sha256" else hashlib.md5
    derived, prev = b"", b""
    while len(derived) < key_len + iv_len:
        prev = H(prev + password + salt).digest()
        derived += prev
    return derived[:key_len], derived[key_len:key_len + iv_len]


def unpad_pkcs7(data: bytes):
    if not data:
        return None
    n = data[-1]
    if n < 1 or n > 16 or n > len(data):
        return None
    if data[-n:] != bytes([n]) * n:
        return None
    return data[:-n]


def aes_cbc_decrypt(key: bytes, iv: bytes, ciphertext: bytes) -> bytes:
    dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    return dec.update(ciphertext) + dec.finalize()


def decrypt_blob(blob_b64: str, password: str, digest: str = "sha256"):
    raw = base64.b64decode(blob_b64)
    if raw[:8] != b"Salted__":
        return None
    salt, ciphertext = raw[8:16], raw[16:]
    key, iv = evp_bytes_to_key(password.encode("utf-8"), salt, 32, 16, digest)
    plain = aes_cbc_decrypt(key, iv, ciphertext)
    return unpad_pkcs7(plain)


def sha256(b: bytes) -> bytes:
    return hashlib.sha256(b).digest()


def readings(plain: bytes):
    out = [("sha256(plaintext)", sha256(plain))]
    if len(plain) >= 32:
        out.append(("first32", plain[:32]))
        out.append(("last32", plain[-32:]))
    if len(plain) >= 64:
        out.append(("sha256(first64)", sha256(plain[:64])))
    stripped = b"".join(plain.split())
    if stripped[:2] in (b"0x", b"0X"):
        stripped = stripped[2:]
    if len(stripped) in (64, 128) and all(c in b"0123456789abcdefABCDEF" for c in stripped):
        try:
            dec = bytes.fromhex(stripped.decode("ascii"))
            if len(dec) == 32:
                out.append(("hex->32", dec))
            elif len(dec) == 64:
                out.append(("hex->first32", dec[:32]))
                out.append(("hex->last32", dec[-32:]))
        except ValueError:
            pass
    token = b"".join(plain.split())
    if 50 <= len(token) <= 53:
        try:
            raw = _b58decode_check(token.decode("ascii"))
            if raw[:1] == b"\x80" and len(raw) in (33, 34):
                out.append(("wif", raw[1:33]))
        except Exception:
            pass
    return out


def _b58decode_check(s: str) -> bytes:
    n = 0
    for ch in s:
        n = n * 58 + B58.index(ch)
    pad = 0
    for ch in s:
        if ch == "1":
            pad += 1
        else:
            break
    full = n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b""
    full = b"\x00" * pad + full
    if hashlib.sha256(hashlib.sha256(full[:-4]).digest()).digest()[:4] != full[-4:]:
        raise ValueError("checksum base58 salah")
    return full[:-4]


def attempt(candidate: str):
    password = hashlib.sha256(candidate.encode("utf-8")).hexdigest()
    plains = [(d, decrypt_blob(BLOB_B64, password, d)) for d in ("sha256", "md5")]
    plains = [(d, p) for d, p in plains if p is not None]
    if not plains:
        return False, {"reason": "padding PKCS7 tidak valid di kedua digest"}
    for digest, plain in plains:
        for name, key_bytes in readings(plain):
            if len(key_bytes) != 32:
                continue
            addr, pub_hex = priv_to_address_uncompressed(key_bytes)
            if addr == TARGET_ADDRESS:
                return True, {
                    "digest": digest, "reading": name, "address": addr,
                    "priv_hex": key_bytes.hex(), "wif": wif_uncompressed(key_bytes),
                }
    return False, {"reason": "padding valid, tak ada reading yg cocok alamat"}


def selftest() -> bool:
    ok = True
    pub = bytes.fromhex(KNOWN_PUBKEY_HEX)
    h160 = hash160(pub)
    addr_known = base58check(b"\x00" + h160)
    part1 = addr_known == TARGET_ADDRESS
    print(f"HASH160(pubkey on-chain asli) -> {TARGET_ADDRESS}: {'OK' if part1 else 'GAGAL'}")
    ok &= part1

    phase2_password = sha256(b"causality").hex()
    recovered = decrypt_blob(PHASE2_BLOB_B64, phase2_password)
    part2 = recovered is not None and PHASE2_MARKER in recovered
    print(f"blob fase-2 dekripsi dgn sha256('causality'): {'OK' if part2 else 'GAGAL'}")
    ok &= part2

    wrong = decrypt_blob(PHASE2_BLOB_B64, "pasti password salah")
    part2b = wrong is None
    print(f"password salah di blob sama -> padding invalid: {'OK' if part2b else 'GAGAL'}")
    ok &= part2b

    raw2 = base64.b64decode(PHASE2_BLOB_B64)
    k2, iv2 = evp_bytes_to_key(phase2_password.encode("utf-8"), raw2[8:16], 32, 16, "md5")
    md5_plain = aes_cbc_decrypt(k2, iv2, raw2[16:])
    part2c = unpad_pkcs7(md5_plain) is None
    print(f"MD5 gagal khusus di blob fase-2: {'OK' if part2c else 'GAGAL'}")
    ok &= part2c

    raw = base64.b64decode(BLOB_B64)
    part3 = raw[:8] == b"Salted__" and len(raw) == 96 and raw[8:16].hex() == "3ab585348552415d"
    print(f"bentuk blob asli (96 byte, salt 3ab585...): {'OK' if part3 else 'GAGAL'}")
    ok &= part3

    # secp256k1 private scalars outside [1, N-1] must be rejected, not
    # silently reduced modulo N (which could create a false address match).
    part4 = (
        priv_to_address_uncompressed(bytes(32)) == (None, None)
        and priv_to_address_uncompressed(N.to_bytes(32, "big")) == (None, None)
        and priv_to_address_uncompressed((N + 1).to_bytes(32, "big")) == (None, None)
        and priv_to_address_uncompressed(b"\\x01") == (None, None)
    )
    print(f"invalid private-scalar range checks: {'OK' if part4 else 'GAGAL'}")
    ok &= part4

    print("SELFTEST OK" if ok else "SELFTEST GAGAL")
    return ok


def _print_result(candidate: str) -> bool:
    matched, info = attempt(candidate)
    if matched:
        print(f"MATCH {info['address']} reading={info['reading']} priv_hex={info['priv_hex']} wif={info['wif']}")
    else:
        print(f"NO MATCH  (candidate={candidate!r})")
    return matched


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("candidate", nargs="?")
    ap.add_argument("--stdin", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--quiet-no-match", action="store_true", help="jangan cetak tiap NO MATCH (utk wordlist besar)")
    args = ap.parse_args()

    if args.selftest:
        return 0 if selftest() else 1

    if args.stdin:
        any_hit = False
        n = 0
        # rockyou.txt dan wordlist bocoran sejenis TIDAK murni UTF-8 (banyak baris latin-1/byte
        # mentah dari kebocoran lama) -- baca ulang stdin sbg biner lalu decode dgn errors="replace"
        # supaya baris rusak diganti karakter pengganti, bukan bikin seluruh proses crash dan
        # kehilangan progres (spt yang terjadi tanpa perbaikan ini).
        stdin_text = io.TextIOWrapper(sys.stdin.buffer, encoding="utf-8", errors="replace")
        for line in stdin_text:
            line = line.rstrip("\n")
            if not line:
                continue
            n += 1
            matched, info = attempt(line)
            if matched:
                print(f"MATCH {info['address']} reading={info['reading']} priv_hex={info['priv_hex']} wif={info['wif']} candidate={line!r}")
                any_hit = True
            elif not args.quiet_no_match:
                pass
            if n % 2000 == 0:
                print(f"... {n} kandidat diuji, 0 match sejauh ini", file=sys.stderr)
        print(f"selesai: {n} kandidat diuji, {'ADA MATCH' if any_hit else '0 match'}", file=sys.stderr)
        return 0 if any_hit else 1

    if not args.candidate:
        ap.print_help()
        return 0
    return 0 if _print_result(args.candidate) else 1


if __name__ == "__main__":
    sys.exit(main())

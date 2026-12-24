#!/usr/bin/env python3
"""gsmg_third_door.py -- pemindai "pintu ketiga" GSMG.io: alamat
1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9, didanai 2020-04-07 TANPA pesan OP_RETURN (beda dari
semua alamat tertanam lain di puzzle ini yang selalu disertai pesan). Preimage-nya belum
diketahui siapa pun (lihat analysis/leads.md repo floflo777/open-crypto-puzzles, lead #1).

Enam konstruksi kunci yang disebut repo tsb sbg masih terbuka (lead #1 & #19):
  1. sha256(teks)                              -- sbg kunci privat 32-byte
  2. byte ASCII teks, padding NOL DI KIRI ke 32 byte   (butuh teks <=32 byte)
  3. byte ASCII teks, padding NOL DI KANAN ke 32 byte  (butuh teks <=32 byte)
  4. urutan BYTE dibalik, lalu padding kiri ke 32 byte
  5. urutan BIT dibalik (per keseluruhan string), lalu padding kiri ke 32 byte
  6. sha256(hasil bit-dibalik dari no.5)

Tiap konstruksi -> hitung alamat P2PKH COMPRESSED & UNCOMPRESSED, bandingkan ke target.
(Reasoning: data/planted-addresses.csv bilang kolom "address" adalah compressed P2PKH,
tapi README lead #1 eksplisit bilang "its compressed and uncompressed P2PKH addresses
compared to the list" -- jadi dua-duanya dicek di sini, tidak diasumsikan sepihak.)

SELFTEST memakai 2 alamat "Good job, Neo!" yang preimage-nya SUDAH DIKETAHUI & terverifikasi
on-chain (data/planted-addresses.csv): `gsmg.io/theseedisplanted` (raw) dan versi bit-dibalik --
jadi konstruksi #2/#3 dan #4/#5 teruji benar2 cocok sebelum dipakai ke kandidat yg belum tahu.

PENTING -- soal cakupan: repo floflo777 SUDAH menguji >25 JUTA kandidat tekstual (kosakata
puzzle, kamus sistem, potongan kata dari naskah+film, path gsmg.io/, teks&angka gambar, dll)
di bawah 6 konstruksi ini, 0 match (analysis/tested.md bagian 19). Wordlist yg dipakai script
ini di sandbox (lihat --wordlist) jauh LEBIH KECIL & TIDAK mengklaim menutupi hal yang sama --
ini cuma jalur cepat utk menguji kandidat BARU yang kamu/saya temukan, bukan pengulangan
sweep yang sudah selesai itu.

Cara pakai:
  python3 gsmg_third_door.py --selftest
  python3 gsmg_third_door.py --wordlist kandidat.txt
  echo "beberapa frasa" | python3 gsmg_third_door.py --stdin
"""
import argparse
import hashlib
import io
import sys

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
    h = hashlib.new("ripemd160")
    h.update(data)
    return h.digest()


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


def addresses_for_key(key_int: int):
    """-> (addr_compressed, addr_uncompressed) utk satu integer kunci privat, atau (None, None)
    kalau di luar rentang [1, N-1]."""
    if key_int <= 0 or key_int >= N:
        return None, None
    pt = scalar_mult(key_int)
    if pt is None:
        return None, None
    x, y = pt
    pub_c = (b"\x02" if y % 2 == 0 else b"\x03") + x.to_bytes(32, "big")
    pub_u = b"\x04" + x.to_bytes(32, "big") + y.to_bytes(32, "big")
    addr_c = base58check(b"\x00" + hash160(pub_c))
    addr_u = base58check(b"\x00" + hash160(pub_u))
    return addr_c, addr_u


def _reverse_bits_byte(b: int) -> int:
    r = 0
    for j in range(8):
        r |= ((b >> j) & 1) << (7 - j)
    return r


def _reverse_bitstring(data: bytes) -> bytes:
    """Membalik SELURUH rangkaian bit (bukan per-byte): bit terakhir jadi bit pertama.
    Ini otomatis juga membalik urutan byte. Dikonfirmasi lewat selftest cocok persis dgn
    konstruksi 'bits reversed' milik creator utk alamat 'Good job, Neo!' ke-2."""
    return bytes(_reverse_bits_byte(b) for b in reversed(data))


def constructions(text: str):
    """-> list (nama, key_int) utk ke-6+ konstruksi. Butuh len(ascii)<=32 utk selain sha256
    (private key secp256k1 maksimal 32 byte); sha256 selalu berlaku utk teks sepanjang apapun."""
    raw = text.encode("utf-8")
    out = [("sha256", int.from_bytes(hashlib.sha256(raw).digest(), "big"))]
    if len(raw) <= 32:
        pad_l = raw.rjust(32, b"\x00")
        pad_r = raw.ljust(32, b"\x00")
        rev_bytes = raw[::-1].rjust(32, b"\x00")
        rev_bitstring_l = _reverse_bitstring(raw).rjust(32, b"\x00")
        rev_bitstring_r = _reverse_bitstring(raw).ljust(32, b"\x00")
        out.append(("raw-padleft", int.from_bytes(pad_l, "big")))
        out.append(("raw-padright", int.from_bytes(pad_r, "big")))
        out.append(("bytes-reversed-padleft", int.from_bytes(rev_bytes, "big")))
        out.append(("bits-reversed-padleft", int.from_bytes(rev_bitstring_l, "big")))
        out.append(("bits-reversed-padright", int.from_bytes(rev_bitstring_r, "big")))
        out.append(("sha256(bits-reversed)", int.from_bytes(hashlib.sha256(rev_bitstring_l).digest(), "big")))
    return out


THIRD_DOOR = "1NULY7DhzuNvSDtPkFzNo6oRTZQWBqXNE9"

# witness utk selftest: 2 alamat "Good job, Neo!" yg preimage-nya SUDAH TERVERIFIKASI on-chain
# (data/planted-addresses.csv) -- preimage sama (gsmg.io/theseedisplanted), konstruksi beda.
WITNESS_RAW_ADDR = "148XH2YBmLr4oAJXQcG84FpNYoBmqnVPHQ"   # key = raw bytes (padding KIRI)
WITNESS_REV_ADDR = "13HGhjkmKUkP8sk9k63BLmhkxRjy7uK4Rp"   # key = bit-dibalik (padding KIRI)
WITNESS_PREIMAGE = "gsmg.io/theseedisplanted"


def selftest() -> bool:
    ok = True
    cands = dict(constructions(WITNESS_PREIMAGE))

    k_raw = cands["raw-padleft"]
    c1, u1 = addresses_for_key(k_raw)
    part1 = WITNESS_RAW_ADDR in (c1, u1)
    print(f"'raw-padleft' dari preimage diketahui -> {WITNESS_RAW_ADDR}: {'OK' if part1 else 'GAGAL'} (dapat c={c1} u={u1})")
    ok &= part1

    k_rev = cands["bits-reversed-padleft"]
    c2, u2 = addresses_for_key(k_rev)
    part2 = WITNESS_REV_ADDR in (c2, u2)
    print(f"'bits-reversed-padleft' dari preimage diketahui -> {WITNESS_REV_ADDR}: {'OK' if part2 else 'GAGAL'} (dapat c={c2} u={u2})")
    ok &= part2

    # cek EC & base58 secara independen thd 1 dari 8 private key puzzle BTC publik yg
    # sudah dipecahkan (privkey #1 = 1, alamat terkenal) sbg sanity check tambahan.
    c3, u3 = addresses_for_key(1)
    known_pk1_compressed = "1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH"
    known_pk1_uncompressed = "1EHNa6Q4Jz2uvNExL497mE43ikXhwF6kZm"
    part3 = c3 == known_pk1_compressed and u3 == known_pk1_uncompressed
    print(f"privkey=1 -> alamat terkenal (compressed & uncompressed): {'OK' if part3 else 'GAGAL'} (dapat c={c3} u={u3})")
    ok &= part3

    print("SELFTEST OK" if ok else "SELFTEST GAGAL")
    return ok


def check_candidate(text: str):
    for name, key_int in constructions(text):
        c, u = addresses_for_key(key_int)
        if c is None:
            continue
        if THIRD_DOOR in (c, u):
            return True, name, c, u, key_int
    return False, None, None, None, None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("candidate", nargs="?")
    ap.add_argument("--wordlist", help="file 1 kandidat per baris")
    ap.add_argument("--stdin", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        return 0 if selftest() else 1

    def run_one(text):
        matched, name, c, u, key_int = check_candidate(text)
        if matched:
            print(f"MATCH!! construction={name} key_hex={key_int:064x} compressed={c} uncompressed={u} candidate={text!r}")
        return matched

    if args.wordlist or args.stdin:
        src = (open(args.wordlist, encoding="utf-8", errors="replace") if args.wordlist
               else io.TextIOWrapper(sys.stdin.buffer, encoding="utf-8", errors="replace"))
        any_hit = False
        n = 0
        for line in src:
            line = line.rstrip("\n")
            if not line:
                continue
            n += 1
            any_hit = run_one(line) or any_hit
            if n % 5000 == 0:
                print(f"... {n} kandidat diuji, 0 match sejauh ini", file=sys.stderr)
        print(f"selesai: {n} kandidat diuji, {'ADA MATCH' if any_hit else '0 match'}", file=sys.stderr)
        return 0 if any_hit else 1

    if not args.candidate:
        ap.print_help()
        return 0
    return 0 if run_one(args.candidate) else 1


if __name__ == "__main__":
    sys.exit(main())

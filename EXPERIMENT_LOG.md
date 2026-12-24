# GSMG Research Hub — Experiment Log

Use one entry per distinct run. Do not replace old results.

## 2026-12-24 — Repository and PR #93 review

- **Reviewer:** ChatGPT (GitHub connector; static source inspection).
- **Repository:** mardll/gsmg-research-hub, branch main.
- **Local files inspected:** FINDINGS.md, scripts/gsmg_lock_oracle.py, scripts/gsmg_third_door.py.
- **External source:** [PR #93](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/pull/93), “Add cryptanalysis of the unsolved SalPhaseIon/Cosmic Duality endgame”.
- **Static review observations:** the joint script searches bounded keyword-derived checkerboard alphabets, two a–i mappings, three transposition modes, three over-encryption choices, and three escape pairs. It uses a SHA-256 EVP-style key derivation and a PKCS#7/printability screen. That screen is not final proof of the puzzle solution.
- **Outcome:** no private key or solution claimed. See [PR93_REPRODUCTION_REPORT.md](./PR93_REPRODUCTION_REPORT.md).

## 2026-12-24 — PR #93 runtime reproduction and independent enumeration audit

- **Reviewer:** ChatGPT.
- **Repository / branch:** mardll/gsmg-research-hub, audit/p0-pr93-deep-audit-v2.
- **Pinned external source:** puzzlehunt/gsmgio-5btc-puzzle commit 2c97f4472bda49f983f3b2fb3da454e665d57e6e.
- **Runtime:** GitHub Actions run [51526572724](https://github.com/mardll/gsmg-research-hub/actions/runs/51526572724), Python 3.12, PyCryptodome 3.23.0.
- **Immutable inputs:** cb2.py = cbf24a9b5e14e59a28621576e00cbaa17edbe2a4; joint_attack.py = 615bb7ef0dd0e6a922ffdb990bfa8fac53b36802; SalPhaseIon blob = 67163fb3c398f3b854a06c2dc656bdeb09054561; Cosmic blob = 88296e78fdb03da5e55a97690bd4ac0fe756a396.
- **CI result:** all four workflow jobs passed. The immutable downloads passed Git blob checks, the known VIC vector passed, and the unmodified joint AES script reached its normal completion marker. The workflow parsed its decode-form count and uploaded the stdout/count artifact.
- **Independent count audit:** a separate stdlib-only Python mirror reproduced 1,440 decoded outputs and 4,904 normalized forms. It found 1,440 unique decoded answers, 4,904 unique normalized forms, zero duplicate answers/forms, and no unknown-symbol skips. Per-output form distribution: 1,012 outputs with four forms; 428 with two forms.
- **AES-hit reporting caveat:** the prior workflow stored the hit count in an artifact, but the artifact contents were not exposed by the metadata response inspected here. Therefore this log does not assert zero AES hits from the green job alone. The workflow is being updated to put the count directly into the job summary.
- **Limitations:** the enumeration is bounded; the SHA-256 EVP / AES-CBC + padding/printability screen is not full target-address verification. No key or solution found.
- **Next:** read the explicit hit count from the updated workflow summary; add independent OpenSSL KDF/AES test vectors and envelope checks.

## Template

### YYYY-MM-DD — Short experiment name
- **Agent / reviewer:**
- **Commit SHA:**
- **Question / hypothesis:**
- **Inputs and provenance:**
- **Exact command:**
- **Environment / dependencies:**
- **Self-tests:**
- **Search space / parameter values:**
- **Candidates or cases tested:**
- **Result:**
- **Independent verification:**
- **Limitations / what this does not prove:**
- **Artifacts / output paths:**
- **Next action:**


## 2026-12-24 — PR #93 bounded AES screen result confirmed

- **Reviewer:** ChatGPT.
- **CI run:** [51528701555](https://github.com/mardll/gsmg-research-hub/actions/runs/51528701555).
- **Pinned source:** puzzlehunt/gsmgio-5btc-puzzle commit 2c97f4472bda49f983f3b2fb3da454e665d57e6e; joint_attack.py Git blob 615bb7ef0dd0e6a922ffdb990bfa8fac53b36802.
- **Environment:** Python 3.12; PyCryptodome 3.23.0.
- **Validation:** independent enumeration audit passed; 1,440 decoder outputs and 4,904 unique normalized forms. Original joint_attack.py ran unmodified and printed: `done. tested 4904 decode-forms against AES. (no SOLVED line above = no hit)`.
- **Count parser:** `decode_forms_tested = 4904`; `reported_solved_hits = 0`.
- **Result:** zero candidates passed the source script's combined AES-CBC / PKCS#7 / >85%-printable screening heuristic for this finite search space.
- **Limitations:** not exhaustive across other mappings, alphabets, escapes, transforms, KDF digests, AES modes, password forms, or the complete multi-stage endgame. A screen hit is not a solution until plaintext structure and the official puzzle target address validate.
- **Outcome:** bounded PR #93 reproduction complete; no key or solution found.


## 2026-12-24 — Issue #108 two-character SalPhaseIon claim audit

- **Reviewer:** ChatGPT.
- **Source:** Issue [#108](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/issues/108); source artifact from [PR #93 pinned commit](https://github.com/puzzlehunt/gsmgio-5btc-puzzle/commit/2c97f4472bda49f983f3b2fb3da454e665d57e6e), dated 2026-06-13.
- **CI:** [run 51530449867](https://github.com/mardll/gsmg-research-hub/actions/runs/51530449867); all four jobs passed, including `ISSUE108_TYPO_AUDIT=PASS`.
- **Input:** 96-byte `Salted__` blob; salt `3ab585348552415d`; decoded-blob SHA256 `9e2831e1b34b5f34796df47ccaf6530d48d371c61a6bff84d60db1064fa7a258`. Public pinned Base64 already has J at zero-based position 18 and s at position 51, before Issue #108 was opened.
- **Method:** raw UTF-8 five-token password; EVP_BytesToKey MD5; AES-256-CBC; PKCS#7.
- **Reproduction:** 79-byte plaintext; SHA256 `1449a2178eea7c0e3fabac8c1ad2afa294be4fc1800c594a025a056e88c626bf`; segments K_C1 (32 B), K_C2 (32 B), E_C (15 B) match Issue #108 exactly.
- **Variant audit:** 4,096 variants across Base64 positions 18 and 51; 64 passed padding. All 64 use J at position 18; all 64 possible values at position 51 pass. There are 64 distinct K_C1 and K_C2 values, but E_C is invariant. The published s variant is the one whose K_C1 equals the WIF cited by Issue #108/#68.
- **Address validation:** K_C1's WIF derives uncompressed P2PKH address `1GKJzHQkgTBwwEGeXetsTMDoUzvwzs9yb4`, not the prize address `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`.
- **Disposition:** intermediate decrypt reproduced; not a prize-key match and not independent proof of the larger CADEIA chain. The Issue #68 WIF cross-reference is disputed and should not be treated as an independent oracle. See `ISSUE108_TWO_TYPO_AUDIT.md`.

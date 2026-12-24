# GSMG Agent Learning Library

Last curated: 2026-12-24
Purpose: give each specialist role a dependable set of references, a study sequence, and practical checks before it contributes to the GSMG.IO research hub. The six OpenAI API profiles consume this file as part of every task prompt; the runner asks each worker to consult its assigned Core references and report what it actually used.

> This is a role-based curriculum, not evidence that separate model processes are currently running. The six configured OpenAI API profiles each have a separate role prompt. Every run receives this library in its repository context and is instructed to consult the relevant Core references using web search. A source link is not proof that an agent has read or mastered it.

## How agents should use this library

1. Read the shared project rules first: `README.md`, `FINDINGS.md`, `TASKS.md`, `AGENT_TASKS.md`, `COORDINATION.md`.
2. Read the Core references assigned to the task's role. Use Further study only when the task needs it.
3. Write a short learning note in the task report: which concepts mattered, which sources were consulted, and what was applied.
4. Turn the lesson into a reproducible check, test vector, source record, or bounded hypothesis. Do not submit a candidate merely to demonstrate that a technique was learned.
5. Cite the exact source version or access date whenever a mutable site, repository, notebook, or archive is used.

## Shared research discipline — every role

- Separate primary evidence, secondary reporting, inference, and speculation.
- Pin repositories to commit SHAs; pin files to blob SHAs; hash downloaded binary artifacts.
- Distinguish an attempted decryption, valid padding, successful round trip, readable plaintext, a recognized structure, and a verified puzzle-specific result. They are not interchangeable.
- Require positive controls: a known input must pass through the same code path before a negative sweep is trusted.
- Define candidate-generation rules and search bounds before running them. Record duplicates and skipped candidates.
- Preserve negative results, command lines, environment versions, and output hashes.
- Never call a finite search exhaustive beyond the exact parameter space tested.

---

## Coordinator — ChatGPT

**Mission:** decompose work, manage dependencies, compare independent reports, resolve contradictions, and keep the project ledger consistent.

**Core references**
- [ACM Artifact Review and Badging](https://www.acm.org/publications/policies/artifact-review-and-badging-current) — a useful standard for asking whether artifacts are available and whether results were independently reproduced.
- [MIT Mathematics for Computer Science (6.042J)](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) — logic, proofs, counting, probability, and careful distinction between definitions and conclusions.
- [GitHub documentation: status checks](https://docs.github.com/en/pull-requests/reference/status-checks) — how required validations contribute to merge readiness.

**Further study**
- [MIT Mystery Hunt — Resources for Beginners](https://web.mit.edu/activities/puzzle/resources.html) — examples of puzzle-hunt collaboration and puzzle-solving practice.
- [GitHub documentation](https://docs.github.com/en) — repository collaboration, issues, pull requests, and automation.

**Required practice**
- Before assigning work, write the question, known evidence, unknown dependencies, acceptance test, and stop condition.
- For every disputed claim, maintain a comparison table with source, date, immutable revision, method, and evidence quality.
- Do not merge a report because its conclusion sounds plausible; require an independent reproduction or an explicit “not reproducible” finding.

## Agent 1 — Cryptography Researcher

**Mission:** understand the exact cryptographic primitives and encodings actually evidenced by the puzzle; distinguish algorithmic facts from guessed modes, KDFs, and passwords.

**Core references**
- [NIST FIPS 197 — Advanced Encryption Standard](https://csrc.nist.gov/pubs/fips/197/final) — authoritative AES specification. The 2023 update is editorial and does not change the AES algorithm.
- [NIST FIPS 180-4 — Secure Hash Standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final) — current final NIST SHA-2 specification; the NIST record notes a planned revision, so check its publication page before relying on a newer edition.
- [NIST Cryptographic Algorithm Validation Program — Secure Hashing](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program/secure-hashing) — SHA-256/SHA-2 validation scope and test-system references for checking known-answer behavior.
- [RFC 2104 — HMAC](https://datatracker.ietf.org/doc/html/rfc2104) — the construction underlying HMAC-based KDF and message authentication.
- [RFC 8018 — PKCS #5 v2.1](https://datatracker.ietf.org/doc/html/rfc8018) — password-based key derivation, including PBKDF2.
- [OpenSSL EVP_BytesToKey manual](https://docs.openssl.org/3.6/man3/EVP_BytesToKey/) — exact legacy derivation of cipher key and IV from password bytes and salt; important for reproducing older OpenSSL conventions.
- [OpenSSL enc manual](https://docs.openssl.org/3.6/man1/openssl-enc/) — command-line semantics for `-pass`, `-K`, `-iv`, `-md`, `-pbkdf2`, salt handling, and encoding.
- [Bitcoin Developer Guide — Wallets](https://developer.bitcoin.org/devguide/wallets.html) — private-key ranges, WIF, compression markers, and why compressed/uncompressed public keys create different P2PKH addresses.
- [Bitcoin Developer Guide — Transactions](https://developer.bitcoin.org/devguide/transactions.html) — P2PKH, scriptPubKey, signature verification, and transaction data.
- [SEC 2 — Recommended Elliptic Curve Domain Parameters](https://www.secg.org/SEC2-Ver-1.0.pdf) — published domain parameters for secp256k1, including p, G, n, and h; pin the exact curve parameters used by Bitcoin.

**Further study**
- [MIT 18.783 — Elliptic Curves](https://ocw.mit.edu/courses/18-783-elliptic-curves-spring-2021/) — finite fields, group law, scalar multiplication, and discrete logarithm background.
- [SageMath — Elliptic Curves over Finite Fields](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_finite_field.html) — a computational reference for checking curve arithmetic independently.
- [Python hashlib documentation](https://docs.python.org/3/library/hashlib.html) — SHA-256, byte semantics, file hashing, and PBKDF2.
- [Cryptopals challenges](https://cryptopals.com/) — practical exercises in block modes, encoding, and cryptographic implementation mistakes; use as training, not as evidence about GSMG.
- [PyCryptodome API documentation](https://pycryptodome.readthedocs.io/en/latest/src/api.html) — concrete AES, hash, HMAC, ECC, and encoding APIs; pin the installed library version before experiments.

**Required practice**
- Reproduce a published AES known-answer test and an OpenSSL `Salted__` test vector with exact bytes.
- Demonstrate the difference between UTF-8 text bytes and hex-decoded raw bytes.
- Verify a WIF/Base58Check test vector, then derive both compressed and uncompressed P2PKH addresses from a known public test key.
- Treat valid PKCS#7 padding as a weak filter, not a proof of correct decryption. Require an independent plaintext structure or puzzle-specific downstream check.
- Do not try arbitrary algorithm/KDF/mode combinations without a source-based reason and a clearly bounded matrix.

## Agent 2 — Puzzle / Artifact Investigator

**Mission:** inspect original puzzle artifacts and clue structure; formulate hypotheses that can be falsified, while avoiding “anything could mean anything” interpretations.

**Core references**
- [MIT Mystery Hunt — Resources for Beginners](https://web.mit.edu/activities/puzzle/resources.html) — puzzle-hunt solving methods, collaborative workflows, and practice puzzles.
- [American Cryptogram Association — Resource Area](https://www.cryptogram.org/resource-area/) — cipher tutorials, worksheets, tools, and educational material.
- [ACA — Sample Issue of The Cryptogram](https://www.cryptogram.org/resource-area/sample-issue-cryptogram/) — worked examples of transposition, checkerboard, null, and other classical cipher families.
- [ExifTool documentation](https://exiftool.org/) — reference for inspecting embedded image/document metadata; metadata is a lead to verify, not proof of author intent.

**Further study**
- [Bellingcat Online Investigation Toolkit](https://bellingcat.gitbook.io/toolkit) — image/video verification, mapping, archiving, and related open-source investigation tools.
- [dCode](https://www.dcode.fr/) — reference calculators for classical ciphers and encodings. Use to check a specified transformation, never to replace provenance or reasoning.
- [Puzzling Stack Exchange](https://puzzling.stackexchange.com/) — broad puzzle techniques and examples; community answers are leads, not authoritative proof.

**Required practice**
- Produce an artifact inventory with filename/URL, exact dimensions or byte length, hash, source date, and any extraction steps.
- For every hypothesis, name the clue, the input object, the exact transformation, expected output format, and a positive control.
- Record rejected readings and explain why they fail. Do not use a tool's “interesting output” as proof unless it also satisfies an independent constraint.

## Agent 3 — Code Engineer

**Mission:** implement deterministic, testable scripts and tooling; make experiments portable and auditable.

**Core references**
- [The Python Tutorial](https://docs.python.org/3/tutorial/) — language fundamentals and maintainable program structure.
- [Python hashlib](https://docs.python.org/3/library/hashlib.html) and [Python unittest](https://docs.python.org/3/library/unittest.html) — byte-safe hashing and built-in tests.
- [pytest documentation](https://docs.pytest.org/en/stable/) — test discovery, fixtures, and parameterized test cases.
- [Hypothesis documentation](https://hypothesis.readthedocs.io/en/latest/) — property-based tests and edge-case generation.
- [GitHub Actions — Building and testing Python](https://docs.github.com/en/actions/tutorials/build-and-test-code/python) — automated CI for test runs.

**Further study**
- [SQLite documentation](https://www.sqlite.org/docs.html) — reliable local storage for experiment records and candidate deduplication.
- [Python argparse](https://docs.python.org/3/library/argparse.html) — stable command-line interfaces for scripts.
- [PyCryptodome API documentation](https://pycryptodome.readthedocs.io/en/latest/src/api.html) — use explicit, version-pinned cipher/hash APIs when implementing reproducible crypto tests.
- [Python profiling documentation](https://docs.python.org/3/library/profile.html) — use cProfile and timeit to locate actual bottlenecks before optimizing.

**Required practice**
- Add unit tests for each transformation and an end-to-end known-vector test.
- Include deterministic seeds, exact input hashes, dependency versions, CLI examples, and meaningful exit codes.
- Make the script fail closed when an input length, encoding, hash, or expected format differs.
- Use parameterized tests for KDF/mode/encoding combinations only when the experiment design explicitly calls for them.
- Do not hardcode an unverified intermediate as if it were a reproducible derivation.

## Agent 4 — Independent Auditor

**Mission:** independently reproduce another agent's result and challenge assumptions, false positives, omitted search dimensions, and overstatements.

**Core references**
- [ACM Artifact Review and Badging](https://www.acm.org/publications/policies/artifact-review-and-badging-current) — emphasizes artifact availability and independent result reproduction.
- [NIST FIPS 197](https://csrc.nist.gov/pubs/fips/197/final) and [RFC 8018](https://datatracker.ietf.org/doc/html/rfc8018) — primary standards for checking crypto details rather than relying on summaries.
- [pytest documentation](https://docs.pytest.org/en/stable/) and [Hypothesis](https://hypothesis.readthedocs.io/en/latest/) — systematic tests, edge cases, and minimized counterexamples.
- [GitHub status checks](https://docs.github.com/en/pull-requests/reference/status-checks) — how validation results should be visible to reviewers.

**Required audit checklist**
- Start from a clean checkout and independently fetch/hash inputs.
- Reproduce at least one positive control and one negative control.
- Verify that the claimed output bytes, size, and SHA-256 match—not just a command's exit code.
- Check alternate encodings (text vs raw bytes), indexing, endian, normalization, and compressed/uncompressed address handling where relevant.
- Check false-positive rates and test whether the downstream structure uniquely supports the claimed result.
- State exactly what was independently reproduced and what was only read in someone else's report.

## Agent 5 — OSINT Researcher

**Mission:** collect public primary evidence and preserve provenance, dates, revisions, and chain-of-custody information.

**Core references**
- [Bellingcat Online Investigation Toolkit](https://bellingcat.gitbook.io/toolkit) — organized tools for open-source research, geolocation, image/video verification, and archiving.
- [Internet Archive Wayback CDX Server API](https://github.com/internetarchive/wayback-cdx-server) — query capture metadata including timestamp, original URL, status, digest, and length.
- [GitHub REST API documentation](https://docs.github.com/en/rest) — repositories, files, commits, issues, and pull requests.
- [GitHub REST API — repository contents](https://docs.github.com/en/rest/repos/contents) — retrieve exact files and record commit/blob provenance.
- [Wayback CDX Server API](https://github.com/internetarchive/wayback-cdx-server) — query capture timestamp, original URL, status, digest, and length; inspect the archived response rather than inferring its content from index metadata.
- [Bitcoin Developer Guide — Transactions](https://developer.bitcoin.org/devguide/transactions.html) — inspect transaction structure and distinguish output scripts from off-chain claims.

**Further study**
- [Internet Archive Wayback Machine](https://web.archive.org/) — archived page captures.
- [Mempool.space](https://mempool.space/) — public Bitcoin transaction/address explorer; corroborate claims with raw transaction data where possible.
- [Mempool REST API reference](https://mempool.space/docs/api/rest) — fetch address, transaction, block, and fee data with reproducible request parameters.

**Required practice**
- Prefer creator-authored pages, original page captures, raw blockchain transactions, and repository history over reposted screenshots or summaries.
- A CDX row proves indexed capture metadata, not that the capture contains the claimed content. Open and hash the archived response.
- Record event date separately from publication, capture, and update dates.
- Keep a source ledger: claim, source URL, author, publication/event date, captured date, immutable revision, exact supporting excerpt, confidence, and contradictions.
- Do not infer that a missing archive capture proves a page never existed; state the limits of the archive.

## Agent 6 — Mathematical Analyst

**Mission:** formalize structures, constraints, and candidate families; estimate search size and likelihood before coding.

**Core references**
- [MIT 6.042J — Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) — logic, proofs, modular arithmetic, graphs, counting, and discrete probability.
- [MIT 18.783 — Elliptic Curves](https://ocw.mit.edu/courses/18-783-elliptic-curves-spring-2021/) — finite fields, group laws, and cryptographic curve mathematics.
- [SageMath — Elliptic Curves over Finite Fields](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_finite_field.html) — computational checks for field and curve operations.

**Further study**
- [MIT 6.042J textbook and problem sets](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/) — proofs and exercises that require explicit assumptions.
- [OEIS](https://oeis.org/) — sequence identification reference. A sequence resemblance is only a lead; require a derivation from puzzle constraints.

**Required practice**
- Write all transformations as explicit functions with domains, codomains, and parameters.
- Estimate combinatorial search size before running it; deduplicate equivalent transformations.
- Use invariants and positive controls to test whether a structural interpretation is meaningful.
- Distinguish exact mathematical consequences from statistical coincidences (for example, short prefix matches).
- Prefer a small set of predictions that can fail over a large set of post-hoc pattern searches.

## Agent 7 — Research Memory / Data Steward (supporting utility, not a seventh OpenAI profile)

**Mission:** preserve the experiment record, index candidate provenance, detect duplicates, and keep data portable.

**Core references**
- [SQLite documentation](https://www.sqlite.org/docs.html) — relational storage, constraints, and transactions.
- [Python hashlib](https://docs.python.org/3/library/hashlib.html) — content hashing for source files and binary inputs.
- [GitHub documentation](https://docs.github.com/en) — immutable commit history, issues, and pull-request record.

**Required practice**
- Maintain an append-only experiment index with unique run IDs, timestamps, agent, branch, commit, source hash, input hashes, command, environment, candidate count, result, and output hash.
- Normalize candidate strings before deduplication only when the normalization is explicitly documented; preserve the original bytes as well.
- Do not merge distinct measures (e.g. password candidates, valid-padding plaintexts, unique plaintexts, and unique keys).
- Never store API tokens, private exports, or derived private-key material in the repository.
- Generate periodic duplicate and provenance reports; do not overwrite historical failures.

---

## Six OpenAI API worker profiles

The repository runs six separate OpenAI Responses API jobs, one for each specialist role below. They use one `OPENAI_API_KEY` but have separate prompts and assignments:

| Profile | Role | Default task | Core preparation |
|---|---|---|---|
| GPT Cryptanalyst | Agent 1 — Cryptography | P0 / Issue #1 | FIPS 197, FIPS 180-4, RFC 8018, RFC 2104, OpenSSL EVP, SEC 2, Bitcoin Wallets |
| GPT Puzzle Investigator | Agent 2 — Puzzle / Artifact | P3 / Issue #9 | MIT Mystery Hunt, ACA, ExifTool, Bellingcat artifact methods |
| GPT Code Engineer | Agent 3 — Code | P5 / Issue #11 | Python, hashlib, unittest, pytest, Hypothesis, PyCryptodome, GitHub Actions, cProfile/timeit |
| GPT Independent Reviewer | Agent 4 — Independent review | P5 / Issue #11 | ACM artifact review, NIST/RFC primary standards, pytest, Hypothesis, clean reproduction checklist |
| GPT OSINT Researcher | Agent 5 — OSINT | P2 / Issue #3; cross-check P4 / Issue #10 | Bellingcat, Wayback CDX, GitHub REST, Bitcoin Developer Guide, Mempool REST API |
| GPT Mathematical Analyst | Agent 6 — Mathematics | P6 / Issue #12; cross-check P3 / Issue #9 | MIT 6.042J, MIT 18.783, SEC 2, SageMath, OEIS |

Each configured worker receives the full learning-library text in the prompt context, plus task-specific role references. It must consult relevant official/primary Core sources, state which sources it actually used, identify a concept applied to the current task, and disclose any source it could not access. Merely seeing a URL or repeating a title does not count as learning.

The Code Engineer profile can draft code, tests, optimization plans, and unified diffs in its report. The current API workflow is intentionally report-only: a human maintainer or authorized coding session must review and apply code changes through a branch and pull request. The Independent Reviewer must not treat the Code Engineer's report as a test run.

## Role-to-resource assignment for the current tasks

| Task | Primary role | Mandatory preparation | Output expected |
|---|---|---|---|
| P0 — PR #93 reproduction | Agent 1 + Agent 3 | AES, OpenSSL KDF, pytest, artifact audit | exact parameter coverage, reproducible test log |
| P1 — Oracle validation | Agent 1 + Agent 3 + Agent 4 | Bitcoin wallets/transactions, hashlib, pytest, ACM artifact review | test vectors, clean self-test output, independent review |
| P2 — Maintained-fork audit | Agent 5 + Agent 2 | Bellingcat, Wayback CDX, GitHub REST, ACA | pinned source map and deduplicated lead list |
| P3 — Third Door | Agent 2 + Agent 6 + Agent 4 | MIT puzzle resources, ACA, MIT 6.042J | source-grounded hypothesis, predeclared bounds, independent test |
| P4 — floflo analysis audit | Agent 5 + Agent 4 | Wayback/GitHub provenance, artifact audit | source-pinned scope and discrepancies |
| P5 — Candidate dedup tooling | Agent 3 + Agent 7 | Python, pytest/Hypothesis, SQLite | tested dedup CLI and append-only index |
| P6 — Chain3/Chain4 | Agent 1 + Agent 6 + Agent 4 | FIPS 197, OpenSSL EVP docs, MIT elliptic curves, audit checklist | byte-level derivation or precise missing-dependency report |

## Onboarding acceptance

A role is considered prepared for a task only after it can:
1. identify the authoritative reference for the key concept;
2. explain the exact concept used in the task without relying on a vague analogy;
3. reproduce one small example or known test vector;
4. state one common false positive or failure mode;
5. apply the concept to one GSMG artifact with its provenance recorded.

A worker that cannot complete these checks should report the gap and ask for a narrowly scoped subtask rather than invent a result.

#!/usr/bin/env python3
"""Extract the canonical Phase 3.2.2 terminal AES blob from a pinned notebook."""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
from pathlib import Path

EXPECTED_RAW_SHA256 = "291dfd6f3e759ec2e272b35a00c24907da70c3e7a9291b4c13605c7b0b4f3de9"
EXPECTED_SALT = bytes.fromhex("b45a5e3d827593ca")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("notebook", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    raw_notebook = args.notebook.read_bytes()
    notebook = json.loads(raw_notebook.decode("utf-8"))
    candidates = []
    for cell_index, cell in enumerate(notebook.get("cells", [])):
        source = cell.get("source", [])
        source_text = "".join(source) if isinstance(source, list) else str(source)
        if "The AES in question is" not in source_text:
            continue
        match = re.search(
            r"The AES in question is\\s*```(?:[A-Za-z0-9_-]+)?\\s*(.*?)```",
            source_text,
            flags=re.DOTALL,
        )
        if not match:
            raise SystemExit(f"Terminal AES code block not found in cell {cell_index}")
        encoded = "".join(match.group(1).split())
        try:
            raw_blob = base64.b64decode(encoded, validate=True)
        except Exception as exc:
            raise SystemExit(f"Invalid Base64 in cell {cell_index}: {exc}")
        candidates.append((cell_index, encoded, raw_blob))

    matching = [
        item for item in candidates
        if len(item[2]) == 96
        and item[2][:8] == b"Salted__"
        and item[2][8:16] == EXPECTED_SALT
    ]
    if len(matching) != 1:
        raise SystemExit(f"Expected exactly one pinned terminal blob; found {len(matching)}")
    cell_index, encoded, raw_blob = matching[0]
    digest = hashlib.sha256(raw_blob).hexdigest()
    if digest != EXPECTED_RAW_SHA256:
        raise SystemExit(f"Terminal blob SHA256 mismatch: {digest}")
    if len(raw_blob[16:]) != 80 or len(raw_blob[16:]) % 16:
        raise SystemExit("Unexpected terminal ciphertext length")

    args.output.write_text(encoded + "\\n", encoding="ascii")
    print(json.dumps({
        "source_notebook": str(args.notebook),
        "source_notebook_sha256": hashlib.sha256(raw_notebook).hexdigest(),
        "cell_index": cell_index,
        "encoded_characters": len(encoded),
        "decoded_blob_bytes": len(raw_blob),
        "salt_hex": raw_blob[8:16].hex(),
        "ciphertext_bytes": len(raw_blob[16:]),
        "decoded_blob_sha256": digest,
        "output": str(args.output),
    }, indent=2, sort_keys=True))
    print("TERMINAL_BLOB322_EXTRACTION=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Print candidates not already present in tracked wordlists.

Exact UTF-8 line matching is the default. --casefold enables an additional
case-insensitive comparison without changing the spelling of emitted lines.
This tool never edits input files.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Iterable


def read_lines(path: Path) -> list[str]:
    try:
        # newline=None normalizes CRLF/CR to LF; splitlines removes terminators only.
        with path.open("r", encoding="utf-8", newline=None) as handle:
            return [line.rstrip("\r\n") for line in handle]
    except (OSError, UnicodeError) as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc


def key_for(value: str, casefold: bool) -> str:
    return value.casefold() if casefold else value


def filter_candidates(candidate_lines: Iterable[str], existing_lines: Iterable[str],
                      casefold: bool = False) -> tuple[list[str], dict[str, int]]:
    existing = {key_for(line, casefold) for line in existing_lines if line != ""}
    seen_input: set[str] = set()
    new_lines: list[str] = []
    nonblank = duplicate_input = existing_matches = 0

    for line in candidate_lines:
        if line == "":
            continue
        nonblank += 1
        key = key_for(line, casefold)
        if key in seen_input:
            duplicate_input += 1
            continue
        seen_input.add(key)
        if key in existing:
            existing_matches += 1
            continue
        new_lines.append(line)

    summary = {
        "input_nonblank": nonblank,
        "input_unique": len(seen_input),
        "duplicate_input": duplicate_input,
        "already_existing": existing_matches,
        "new_candidates": len(new_lines),
    }
    return new_lines, summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate_file", type=Path)
    parser.add_argument("--against", action="append", type=Path, default=[],
                        help="existing wordlist; may be supplied more than once")
    parser.add_argument("--casefold", action="store_true",
                        help="also compare case-insensitively (default: exact)")
    parser.add_argument("--json", action="store_true",
                        help="print a JSON object with candidates and summary")
    parser.add_argument("--output", type=Path,
                        help="write new candidates to this file instead of stdout")
    args = parser.parse_args()

    try:
        candidates = read_lines(args.candidate_file)
        existing: list[str] = []
        for path in args.against:
            existing.extend(read_lines(path))
        new_lines, summary = filter_candidates(candidates, existing, args.casefold)
        if args.output:
            args.output.write_text("".join(line + "\n" for line in new_lines),
                                   encoding="utf-8")
        elif args.json:
            print(json.dumps({"summary": summary, "candidates": new_lines},
                             ensure_ascii=False, indent=2))
        else:
            for line in new_lines:
                print(line)
        print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Look for a July 2019 Common Crawl capture of Wattpad part 720888559.

The report contains only capture metadata, paragraph hashes/lengths, and
bounded character-diff summaries. It never republishes chapter prose.
"""
from __future__ import annotations

from html.parser import HTMLParser
import gzip
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
CURRENT_FILE = ROOT / "ci" / "base_chapter_lf.txt"
OUT_FILE = ROOT / "aoi_rbb_cc_2019_30_report.json"
INDEX = "https://index.commoncrawl.org/CC-MAIN-2019-30-index"
UA = "AoiRBB-Historical-Source-Audit/1.0 (research; single URL)"
TARGETS = [
    "https://www.wattpad.com/720888559-second",
    "http://www.wattpad.com/720888559-second",
    "www.wattpad.com/story/720888559-second",
]
MAX_RECORDS = 40
MAX_RECORD_BYTES = 3_000_000


def get(url: str, headers: dict[str, str] | None = None, timeout: int = 60) -> bytes:
    req = Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urlopen(req, timeout=timeout) as response:
        return response.read()


class ParagraphParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.paragraphs: list[dict] = []
        self.current: dict | None = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag.lower() == "p":
            if self.current is not None:
                self.paragraphs.append(self.current)
            self.current = {"pid": attrs.get("data-p-id"), "text": ""}
        elif tag.lower() == "br" and self.current is not None:
            self.current["text"] += "\n"

    def handle_endtag(self, tag):
        if tag.lower() == "p" and self.current is not None:
            self.paragraphs.append(self.current)
            self.current = None

    def handle_data(self, data):
        if self.current is not None:
            self.current["text"] += data

    def finish(self):
        if self.current is not None:
            self.paragraphs.append(self.current)
            self.current = None
        return self.paragraphs


def digest(text: str) -> str:
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def query_index(target: str) -> tuple[list[dict], str | None]:
    params = urlencode({
        "url": target,
        "output": "json",
        "limit": "20",
        "filter": "status:200",
        "fl": "url,timestamp,status,filename,offset,length,digest"
    })
    url = f"{INDEX}?{params}"
    try:
        raw = get(url, timeout=90).decode("utf-8", errors="replace")
        records = [json.loads(line) for line in raw.splitlines() if line.strip()]
        return records, None
    except HTTPError as exc:
        detail = exc.read(500).decode("utf-8", errors="replace")
        return [], f"HTTP {exc.code}: {detail}"
    except (URLError, TimeoutError, OSError, ValueError) as exc:
        return [], f"{type(exc).__name__}: {exc}"


def read_warc(record: dict) -> tuple[bytes | None, str | None]:
    try:
        filename = str(record["filename"])
        offset = int(record["offset"])
        length = int(record["length"])
        if length <= 0 or length > MAX_RECORD_BYTES:
            return None, f"record length outside limit: {length}"
        url = "https://data.commoncrawl.org/" + filename
        raw = get(url, headers={"Range": f"bytes={offset}-{offset+length-1}"}, timeout=120)
        try:
            uncompressed = gzip.decompress(raw)
        except OSError:
            uncompressed = raw

        # WARC headers end at first blank line; HTTP headers at the next.
        first = uncompressed.find(b"\r\n\r\n")
        if first < 0:
            return None, "WARC header terminator missing"
        http_payload = uncompressed[first + 4:]
        second = http_payload.find(b"\r\n\r\n")
        if second < 0:
            return None, "HTTP header terminator missing"
        headers = http_payload[:second].decode("latin-1", errors="replace")
        body = http_payload[second + 4:]
        if re.search(r"(?im)^content-encoding:\s*gzip", headers):
            try:
                body = gzip.decompress(body)
            except OSError:
                pass
        return body, None
    except (KeyError, HTTPError, URLError, TimeoutError, OSError, ValueError) as exc:
        return None, f"{type(exc).__name__}: {exc}"


def first_diff(a: str, b: str) -> dict:
    lim = min(len(a), len(b))
    pos = next((i for i in range(lim) if a[i] != b[i]), lim)
    return {
        "first_difference_offset": pos,
        "old_char_codepoint": ord(a[pos]) if pos < len(a) else None,
        "current_char_codepoint": ord(b[pos]) if pos < len(b) else None,
        "old_length": len(a),
        "current_length": len(b),
    }


def main() -> int:
    current_raw = CURRENT_FILE.read_text(encoding="utf-8")
    current = current_raw.replace("\r", "").split("\n\n")
    assert len(current) == 273
    current_hashes = [digest(p) for p in current]

    all_records: dict[tuple, dict] = {}
    query_results = []
    for target in TARGETS:
        records, error = query_index(target)
        query_results.append({"target_pattern": target, "records": len(records), "error": error})
        print(json.dumps({"query": target, "records": len(records), "error": error}), flush=True)
        for record in records:
            key = (
                record.get("url"), record.get("timestamp"),
                record.get("filename"), record.get("offset")
            )
            all_records[key] = record
        time.sleep(0.4)

    records = sorted(
        all_records.values(),
        key=lambda x: str(x.get("timestamp", ""))
    )[:MAX_RECORDS]

    all_no_capture = bool(query_results) and all(
        not q["records"] and (q["error"] is None or "No Captures found" in q["error"])
        for q in query_results
    )
    has_index_errors = any(
        q["error"] and "No Captures found" not in q["error"]
        for q in query_results
    )
    initial_status = (
        "CAPTURES_FOUND" if records else
        "INDEX_QUERY_INDETERMINATE" if has_index_errors else
        "NO_CAPTURE_FOUND" if all_no_capture else
        "NO_CAPTURE_FOUND"
    )
    report = {
        "status": initial_status,
        "collection": "CC-MAIN-2019-30",
        "crawl_window": "2019-07-15 through 2019-07-24",
        "targets": TARGETS,
        "query_results": query_results,
        "current_source": {
            "file": "ci/base_chapter_lf.txt",
            "paragraphs": len(current),
            "joined_LFLF_md5": digest("\n\n".join(current)),
        },
        "captures": [],
        "privacy_note": "Only metadata and hash/diff summaries are stored; page prose is not copied into this report."
    }

    for record in records:
        entry = {
            "url": record.get("url"),
            "timestamp": record.get("timestamp"),
            "status": record.get("status"),
            "mime": record.get("mime"),
            "digest": record.get("digest"),
            "length": record.get("length"),
            "filename": record.get("filename"),
            "offset": record.get("offset"),
        }
        body, error = read_warc(record)
        if body is None:
            entry["fetch_error"] = error
            report["captures"].append(entry)
            continue

        charset = "utf-8"
        # Prefer response header charset when present.
        # The body normally contains an early meta charset declaration.
        head = body[:8192].decode("latin-1", errors="replace")
        meta = re.search(r"(?i)charset\s*=\s*['\"]?([\w-]+)", head)
        if meta:
            charset = meta.group(1)
        try:
            html = body.decode(charset, errors="replace")
        except LookupError:
            charset = "utf-8"
            html = body.decode("utf-8", errors="replace")

        parser = ParagraphParser()
        parser.feed(html)
        old_paras = parser.finish()
        old_texts = [x["text"] for x in old_paras]
        old_hashes = [digest(x) for x in old_texts]
        mismatches = []
        for i, (old, new) in enumerate(zip(old_texts, current), start=1):
            if old != new:
                mismatches.append({
                    "paragraph": i,
                    "old_md5": old_hashes[i-1],
                    "current_md5": current_hashes[i-1],
                    "old_pid": old_paras[i-1]["pid"],
                    "old_pid_matches_old_md5": old_paras[i-1]["pid"] == old_hashes[i-1],
                    **first_diff(old, new)
                })
        entry["http_body_bytes"] = len(body)
        entry["charset_used"] = charset
        entry["captured_paragraphs"] = len(old_texts)
        entry["current_paragraphs"] = len(current)
        entry["paragraph_count_matches"] = len(old_texts) == len(current)
        entry["exact_paragraph_matches"] = sum(
            1 for a, b in zip(old_texts, current) if a == b
        )
        entry["mismatched_paragraphs"] = mismatches
        entry["extra_or_missing_paragraphs"] = len(old_texts) - len(current)
        entry["captured_joined_lflf_md5"] = digest("\n\n".join(old_texts))
        entry["captured_joined_crlfcrlf_md5"] = digest("\r\n\r\n".join(old_texts))
        report["captures"].append(entry)
        time.sleep(0.4)

    if report["captures"] and any(
        c.get("captured_paragraphs") == 273 for c in report["captures"]
    ):
        report["status"] = "USABLE_PARAGRAPH_CAPTURE_FOUND"
    elif report["captures"]:
        report["status"] = "CAPTURES_FOUND_BUT_NOT_FULL_PARAGRAPH_CAPTURE"
    elif has_index_errors:
        report["status"] = "INDEX_QUERY_INDETERMINATE"

    OUT_FILE.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

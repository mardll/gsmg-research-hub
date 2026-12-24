#!/usr/bin/env python3
"""Audit public Naddiseo GSMG research files without treating keyword matches as evidence."""
from __future__ import annotations
import argparse, hashlib, json, os, pathlib, re, urllib.error, urllib.request
from datetime import datetime, timezone

TERMS = re.compile(r"salphaseion|cosmic duality|third door|1nuly7|matrixsumlist|dbbi|faed|private key|aes|vic cipher|unverified|prime|yellow|blue|close friends|hidden laptop|last words before archi choice", re.I)
SUFFIXES = {".md", ".ipynb", ".py", ".txt"}

def request(url, token):
    headers = {"User-Agent": "gsmg-research-hub-public-audit/1.0", "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        headers["Authorization"] = "Bearer " + token
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return response.read()

def text_of(raw, path):
    if path.lower().endswith(".ipynb"):
        try:
            nb = json.loads(raw.decode("utf-8"))
            chunks = []
            for cell in nb.get("cells", []):
                src = cell.get("source", [])
                chunks.append("".join(src) if isinstance(src, list) else str(src))
                for output in cell.get("outputs", []):
                    val = output.get("text", [])
                    if isinstance(val, list):
                        chunks.append("".join(str(x) for x in val))
            return "\n".join(chunks)
        except (UnicodeDecodeError, json.JSONDecodeError):
            pass
    return raw.decode("utf-8", "replace")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="Naddiseo/gsmgio-5btc-puzzle")
    ap.add_argument("--output-dir", default="fork-audit")
    args = ap.parse_args()
    token = os.environ.get("GITHUB_TOKEN")
    root = "https://api.github.com/repos/" + args.repo
    meta = json.loads(request(root, token).decode("utf-8"))
    branch = meta["default_branch"]
    tree = json.loads(request(root + "/git/trees/" + branch + "?recursive=1", token).decode("utf-8"))
    commits = json.loads(request(root + "/commits?per_page=20", token).decode("utf-8"))
    selected = []
    for item in tree.get("tree", []):
        path = item.get("path", "")
        low = path.lower()
        suffix = pathlib.PurePosixPath(low).suffix
        keep = (low == "readme.md" or low.startswith("unverified/") or suffix in SUFFIXES)
        if item.get("type") == "blob" and keep and (item.get("size") or 0) <= 500000:
            selected.append(item)
    out = pathlib.Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    docs = []
    for item in selected:
        path = item["path"]
        entry = {"path": path, "git_blob_sha": item.get("sha"), "size": item.get("size"), "downloaded": False, "sha256": None, "keyword_hits": []}
        url = "https://raw.githubusercontent.com/" + args.repo + "/" + branch + "/" + path
        try:
            raw = request(url, token)
            content = text_of(raw, path)
            entry["downloaded"] = True
            entry["sha256"] = hashlib.sha256(raw).hexdigest()
            entry["characters"] = len(content)
            for line_no, line in enumerate(content.splitlines(), 1):
                if TERMS.search(line):
                    entry["keyword_hits"].append({"line": line_no, "text": line[:350]})
            entry["keyword_hits"] = entry["keyword_hits"][:200]
        except (urllib.error.URLError, TimeoutError, ValueError) as exc:
            entry["download_error"] = str(exc)
        docs.append(entry)
    result = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "repository": args.repo, "default_branch": branch,
        "repository_updated_at": meta.get("updated_at"),
        "tree_truncated": tree.get("truncated", False),
        "recent_commits": [{
            "sha": c.get("sha"),
            "date": (c.get("commit", {}).get("author", {}) or {}).get("date"),
            "author": (c.get("author") or {}).get("login"),
            "subject": (c.get("commit", {}).get("message") or "").splitlines()[0],
            "url": c.get("html_url")
        } for c in commits],
        "selected_file_count": len(selected), "documents": docs,
        "caveat": "Keyword matches are navigation aids only, not verified findings or a solution."
    }
    (out / "naddiseo_fork_audit.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# Naddiseo fork audit", "", "- Generated UTC: " + result["generated_utc"], "- Repository: https://github.com/" + args.repo, "- Branch: " + branch, "- Files indexed: " + str(len(selected)), "- Tree truncated: " + str(result["tree_truncated"]), "", "## Recent commits", ""]
    for c in result["recent_commits"]:
        lines.append("- " + str(c["date"]) + " | " + str(c["sha"])[:12] + " | " + str(c["subject"]) + " | " + str(c["author"] or "unknown"))
    lines.extend(["", "## Selected source files", ""])
    for doc in docs:
        lines.extend(["### " + doc["path"], "- Git blob SHA: " + str(doc["git_blob_sha"]) + "; downloaded: " + str(doc["downloaded"])])
        if doc.get("download_error"):
            lines.append("- Download error: " + doc["download_error"])
        for hit in doc["keyword_hits"][:25]:
            lines.append("- L" + str(hit["line"]) + ": " + hit["text"])
        lines.append("")
    lines.extend(["## Caveat", "", result["caveat"], ""])
    (out / "naddiseo_fork_audit.md").write_text("\n".join(lines), encoding="utf-8")
    print("Indexed " + str(len(selected)) + " files from " + args.repo + "@" + branch + "; tree_truncated=" + str(result["tree_truncated"]))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

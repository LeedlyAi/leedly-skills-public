#!/usr/bin/env python3
"""Fail if anything in this repository looks like private data.

Two sources of patterns:
  1. Structural patterns below (Notion links and IDs, raw UUIDs, 32-hex IDs).
  2. A private term list passed in the LEAK_GATE_TERMS environment variable
     (one case-insensitive regex per line). It lives in a CI secret so the
     list itself never ships in this public repo.

Checks every tracked file, every file inside every .zip, and every commit
author and committer name and email in history.
"""
import os, re, subprocess, sys, zipfile, io

STRUCTURAL = [
    r"notion\.so", r"notion\.site", r"app\.notion\.com", r"notion\.com/p/",
    r"collection://",
    r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
    r"\b[0-9a-f]{32}\b",
]

def main():
    raw = os.environ.get("LEAK_GATE_TERMS", "")
    terms = [t.strip() for t in raw.splitlines() if t.strip() and not t.startswith("#")]
    if not terms and os.environ.get("LEAK_GATE_ALLOW_NO_TERMS") != "1":
        print("FAIL: LEAK_GATE_TERMS is empty. The private term list is required.")
        return 1
    pats = [(p, re.compile(p, re.I)) for p in STRUCTURAL + terms]
    hits = []

    def scan(label, text):
        for n, line in enumerate(text.splitlines(), 1):
            for i, (src, rx) in enumerate(pats):
                if rx.search(line):
                    # never echo private terms back into public CI logs
                    shown = src if i < len(STRUCTURAL) else f"private term #{i - len(STRUCTURAL) + 1}"
                    hits.append(f"{label}:{n}: matches {shown}")

    files = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout.split("\n")
    for f in filter(None, files):
        if f == "scripts/leak_gate.py":
            continue
        data = open(f, "rb").read()
        if f.endswith(".zip"):
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for name in z.namelist():
                    scan(f"{f}!{name}", z.read(name).decode("utf-8", "replace"))
        else:
            scan(f, data.decode("utf-8", "replace"))

    log = subprocess.run(["git", "log", "--all", "--format=%an <%ae> / %cn <%ce>"],
                         capture_output=True, text=True, check=True).stdout
    scan("git-history-authors", log)

    if hits:
        print(f"FAIL: {len(hits)} possible leak(s)")
        print("\n".join(hits))
        return 1
    print(f"PASS: {len(files)} files, {len(pats)} patterns, history authors clean")
    return 0

if __name__ == "__main__":
    sys.exit(main())

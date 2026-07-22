#!/usr/bin/env python3
"""
validate_frontmatter.py

Typed-frontmatter schema gate for the authored vault families. Validates note
frontmatter against per-vault schemas.

Per E-02 decision Q2, only the GTD vault declares a mandatory schema; the other
methodology vaults defer typed-frontmatter specifics to their implementation
plan, so their frontmatter is parsed but not schema-checked. A note with no
frontmatter is skipped.

The parser is intentionally stdlib-only and handles the flat "key: value"
frontmatter these vaults use, so CI needs no third-party YAML dependency.

testing/ is excluded (generated content, covered by its own answer-key gate).

Usage:
    python3 validate_frontmatter.py
    python3 validate_frontmatter.py methodologies/gtd

Exit 0 if all frontmatter validates; 1 otherwise.
"""

import os
import re
import sys

DEFAULT_ROOTS = ["methodologies", "roles"]
EXCLUDE_DIRS = {"testing", "_local", ".git", "node_modules", ".github"}

_FM_RE = re.compile(r"^---\n(.*?)\n---", re.S)
_KV_RE = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")

# GTD schema (E-02d): allowed scalar values for the typed action-note fields.
_GTD_STATUS = {"inbox", "next", "waiting", "someday", "done"}
_GTD_TYPE = {"action", "project", "reference"}
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def parse_frontmatter(text):
    """Return a dict of scalar key -> value for a note's frontmatter, or None."""
    m = _FM_RE.search(text)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        kv = _KV_RE.match(line)
        if kv:
            fm[kv.group(1)] = kv.group(2).strip().strip('"').strip("'")
    return fm


def validate_gtd(fm):
    """Return a list of schema-violation messages for one GTD note."""
    errs = []
    status = fm.get("status")
    if status not in (None, "") and status not in _GTD_STATUS:
        errs.append(f"status '{status}' not in {sorted(_GTD_STATUS)}")
    typ = fm.get("type")
    if typ not in (None, "") and typ not in _GTD_TYPE:
        errs.append(f"type '{typ}' not in {sorted(_GTD_TYPE)}")
    due = fm.get("due")
    if due and not _DATE_RE.match(due):
        errs.append(f"due '{due}' is not YYYY-MM-DD")
    return errs


def iter_markdown_files(roots):
    for root in roots:
        if os.path.isfile(root) and root.endswith(".md"):
            yield root
        elif os.path.isdir(root):
            for dp, dirs, files in os.walk(root):
                dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
                for fn in sorted(files):
                    if fn.endswith(".md"):
                        yield os.path.join(dp, fn)


def main():
    roots = sys.argv[1:] or DEFAULT_ROOTS
    roots = [r for r in roots if os.path.exists(r)]
    if not roots:
        print("validate_frontmatter: no authored-vault roots present; nothing to check.")
        return 0
    checked = 0
    bad = 0
    for path in iter_markdown_files(roots):
        norm = path.replace("\\", "/")
        with open(path, encoding="utf-8") as fh:
            fm = parse_frontmatter(fh.read())
        if fm is None:
            continue
        checked += 1
        errs = validate_gtd(fm) if "methodologies/gtd/" in norm else []
        for e in errs:
            bad += 1
            print(f"{path}: {e}")
    print()
    if bad:
        print(f"FAIL: {bad} frontmatter schema violation(s).")
        return 1
    print(f"PASS: frontmatter valid across {checked} note(s) with frontmatter.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

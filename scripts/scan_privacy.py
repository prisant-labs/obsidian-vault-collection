#!/usr/bin/env python3
"""
scan_privacy.py

Privacy gate for the authored vault families (methodologies, roles). Authored
vaults must use illustrative fictional content only; this fails if a note
contains something that looks like real personal contact data.

To stay clear of false positives it keys on shapes that are almost always real
contact info - email addresses and phone-formatted numbers (3-3-4 with
separators) - not bare digit runs, so a Zettelkasten timestamp ID like
202607221015 or a date like 2026-08-15 never trips it. Values reserved for
documentation are allowed: emails at example.com / .org / .net and phone numbers
in the reserved 555-01xx exchange. Use those conventions in vault content.

testing/ is excluded (generated content, no personal data by construction).

Usage:
    python3 scan_privacy.py                  # scan the default roots
    python3 scan_privacy.py methodologies    # scan specific roots

Exit 0 if no likely-real personal data is found; 1 otherwise.
"""

import os
import re
import sys

DEFAULT_ROOTS = ["methodologies", "roles"]
EXCLUDE_DIRS = {"testing", "_local", ".git", "node_modules", ".github"}

def _email_allowed(domain):
    """True for a reserved documentation domain. The registrable part must be
    example.<tld>: example.com/.net/.org (RFC 2606) and any single-TLD example
    domain (example.edu and the like), plus subdomains of them (hpc.example.net).
    A real host with 'example' only as a subdomain (example.attacker.com) or as a
    look-alike second level (example-lab.net) is not allowed, because its
    registrable label is not 'example'."""
    labels = domain.lower().split(".")
    return len(labels) >= 2 and labels[-2] == "example"
# 555-0100 through 555-0199 is the reserved fictional exchange.
_ALLOWED_PHONE = re.compile(r"555[-.\s]?01\d\d")

_EMAIL_RE = re.compile(r"\b[\w.+-]+@([\w-]+\.[\w.-]+)\b")
# Phone-shaped only: three, three, four digits with separators, optionally
# parenthesized area code. Bare digit runs (IDs, dates) do not match.
_PHONE_RE = re.compile(r"(?:\(\d{3}\)\s?|\b\d{3}[-.\s])\d{3}[-.\s]\d{4}\b")
_FENCE_RE = re.compile(r"```.*?```", re.S)
_INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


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


def scan_file(path):
    """Return a list of (kind, matched-text) for likely-real personal data."""
    findings = []
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    # Strip code so example snippets do not trip the scan.
    text = _FENCE_RE.sub(" ", text)
    text = _INLINE_CODE_RE.sub(" ", text)
    for m in _EMAIL_RE.finditer(text):
        if not _email_allowed(m.group(1)):
            findings.append(("email", m.group(0)))
    for m in _PHONE_RE.finditer(text):
        if not _ALLOWED_PHONE.search(m.group(0)):
            findings.append(("phone", m.group(0).strip()))
    return findings


def main():
    roots = sys.argv[1:] or DEFAULT_ROOTS
    roots = [r for r in roots if os.path.exists(r)]
    if not roots:
        print("scan_privacy: no authored-vault roots present; nothing to scan.")
        return 0
    total = 0
    bad = 0
    for path in iter_markdown_files(roots):
        total += 1
        for kind, hit in scan_file(path):
            bad += 1
            print(f"{path}: possible real {kind}: {hit!r} "
                  f"(use a reserved example.com address or a 555-01xx number)")
    print()
    if bad:
        print(f"FAIL: {bad} possible real personal-data item(s) across {total} file(s).")
        return 1
    print(f"PASS: no likely-real personal data across {total} file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

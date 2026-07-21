#!/usr/bin/env python3
"""
check_links.py

Local link-resolution gate (E-01 AC-7). Verifies that every relative Markdown
link in the docs and the authored vault families resolves to a file that exists.

It deliberately does NOT check the generated testing vaults: those contain
intentional dangling wikilinks (for example "[[note-related]]") planted as parser
bait, so link-checking them would fail by design. It also ignores external URLs
and pure in-page anchors, which are out of scope for a local, offline,
deterministic gate. Fenced and inline code are stripped before scanning so a
link that appears inside a code sample is never mistaken for a real link.

Usage:
    python3 check_links.py                  # check the default roots
    python3 check_links.py docs README.md   # check only these paths

Exit 0 if every relative link resolves; 1 otherwise.
"""

import os
import re
import sys

# Default roots to scan. testing/ and _local/ are excluded on purpose (see
# module docstring). Authored families are listed now so this gate covers them
# automatically once they land; missing roots are skipped without error.
DEFAULT_ROOTS = [
    "docs", "methodologies", "roles",
    "README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md",
    "CHANGELOG.md", "AGENTS.md", "CLAUDE.md",
]

# Directories never descended into, even if reached from a root.
EXCLUDE_DIRS = {"testing", "_local", ".git", "node_modules", ".github"}

_FENCE_RE = re.compile(r"```.*?```", re.S)
_INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
# [text](target) and ![alt](target); captures the target.
_MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def is_checkable(target):
    """True for a relative filesystem link we should resolve locally."""
    t = target.strip()
    if not t or t.startswith("#"):
        return False          # empty or pure in-page anchor
    if _SCHEME_RE.match(t):
        return False          # http:, https:, mailto:, and similar
    return True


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


def check_file(path):
    """Return a list of (link, reason) for unresolved links in one file."""
    broken = []
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    text = _FENCE_RE.sub("", text)
    text = _INLINE_CODE_RE.sub("", text)
    base = os.path.dirname(path)
    for target in _MD_LINK_RE.findall(text):
        if not is_checkable(target):
            continue
        pathpart = target.split("#", 1)[0].strip()   # drop any anchor fragment
        if not pathpart:
            continue
        resolved = os.path.normpath(os.path.join(base, pathpart))
        if not os.path.exists(resolved):
            broken.append((target, f"no such file: {resolved}"))
    return broken


def main():
    roots = sys.argv[1:] or DEFAULT_ROOTS
    roots = [r for r in roots if os.path.exists(r)]
    if not roots:
        print("check_links: no roots to scan", file=sys.stderr)
        return 0
    total = 0
    bad = 0
    for path in iter_markdown_files(roots):
        total += 1
        for link, reason in check_file(path):
            bad += 1
            print(f"{path}: broken link {link!r} - {reason}")
    print()
    if bad:
        print(f"FAIL: {bad} broken link(s) across {total} file(s).")
        return 1
    print(f"PASS: all relative links resolve across {total} file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

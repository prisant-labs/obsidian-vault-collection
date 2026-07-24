#!/usr/bin/env python3
"""
check_links.py

Local link-resolution gate (E-01 AC-7, extended for authored vaults). Verifies
that links resolve to files that exist, in two forms:

- Relative Markdown links "[text](path)" in the docs and the authored vault
  families - the target file must exist.
- Obsidian "[[wikilinks]]" inside an authored vault (methodology-vaults/, role-vaults/) -
  the target must resolve to a note within that same vault, by basename (how
  Obsidian resolves them) or by a vault-relative path.

It deliberately does NOT check the generated testing vaults: those contain
intentional dangling wikilinks ("[[note-related]]") planted as parser bait, so
link-checking them would fail by design. External URLs and pure in-page anchors
are out of scope. Fenced and inline code are stripped before scanning so a link
inside a code sample is never mistaken for a real link.

Usage:
    python3 check_links.py                        # check the default roots
    python3 check_links.py methodology-vaults/gtd  # check only these paths

Exit 0 if every link resolves; 1 otherwise.
"""

import os
import re
import sys

# Default roots to scan. testing-vaults/ and _local/ are excluded on purpose.
DEFAULT_ROOTS = [
    "docs", "methodology-vaults", "role-vaults",
    "README.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md",
    "CHANGELOG.md", "AGENTS.md", "CLAUDE.md",
]

EXCLUDE_DIRS = {"testing-vaults", "_local", ".git", "node_modules", ".github"}
# Wikilinks are resolved only inside these authored vault families.
AUTHORED_FAMILIES = ("methodology-vaults", "role-vaults")

_FENCE_RE = re.compile(r"```.*?```", re.S)
_INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
_MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
_WIKILINK_RE = re.compile(r"!?\[\[([^\]\n]+?)\]\]")
_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def is_checkable(target):
    """True for a relative filesystem link we should resolve locally."""
    t = target.strip()
    if not t or t.startswith("#"):
        return False
    if _SCHEME_RE.match(t):
        return False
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


def vault_root_for(path):
    """If path is inside methodology-vaults/<slug>/ or role-vaults/<slug>/, return that
    vault root (the <slug> directory); else None. Wikilinks are resolved only
    within a vault, matching how Obsidian scopes them."""
    norm = path.replace("\\", "/")
    for fam in AUTHORED_FAMILIES:
        key = fam + "/"
        pos = 0 if norm.startswith(key) else norm.find("/" + key)
        if norm.startswith(key):
            after = norm[len(key):]
            prefix = key
        elif pos != -1:
            i = pos + 1 + len(key)
            after = norm[i:]
            prefix = norm[:i]
        else:
            continue
        parts = after.split("/", 1)
        if len(parts) < 2:  # a file directly under the family, not in a vault
            return None
        return prefix + parts[0]
    return None


_vault_index_cache = {}


def vault_index(root):
    """Return (basenames-lowercased, relpaths-lowercased) for every file in a vault."""
    if root in _vault_index_cache:
        return _vault_index_cache[root]
    basenames, relpaths = set(), set()
    for dp, _dirs, files in os.walk(root):
        for fn in files:
            rel = os.path.relpath(os.path.join(dp, fn), root).replace("\\", "/")
            relpaths.add(rel.lower())
            basenames.add(os.path.splitext(fn)[0].lower())
    idx = (basenames, relpaths)
    _vault_index_cache[root] = idx
    return idx


def resolve_wikilink(target, vault_root):
    """True if a [[target]] resolves to a file within the vault."""
    basenames, relpaths = vault_index(vault_root)
    tl = target.lower()
    if os.path.splitext(tl)[0] in basenames:   # basename match (Obsidian default)
        return True
    return tl in relpaths or (tl + ".md") in relpaths  # vault-relative path


def in_templates(path, vault_root):
    """Template notes carry placeholder wikilinks by design ("[[Note title]]"),
    so wikilink resolution skips any note inside a Templates folder."""
    rel = os.path.relpath(path, vault_root).replace("\\", "/").lower()
    return any(seg == "templates" for seg in rel.split("/")[:-1])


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
        pathpart = target.split("#", 1)[0].strip()
        if not pathpart:
            continue
        resolved = os.path.normpath(os.path.join(base, pathpart))
        if not os.path.exists(resolved):
            broken.append((target, f"no such file: {resolved}"))

    vault_root = vault_root_for(path)
    if vault_root and not in_templates(path, vault_root):
        for raw in _WIKILINK_RE.findall(text):
            target = raw.split("|", 1)[0].split("#", 1)[0].strip()
            if target and not resolve_wikilink(target, vault_root):
                broken.append((f"[[{raw}]]", f"unresolved wikilink in vault {vault_root}"))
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
    print(f"PASS: all links resolve across {total} file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
validate_frontmatter.py

Typed-frontmatter schema gate for the authored vault families. Validates note
frontmatter against a per-vault schema registry.

Each authored vault that declares a typed key note type registers a schema here
(E-02 decision Q2 for methodologies; E-03 baseline AC-7 for roles). A schema
lists the allowed values for enum fields and the fields that must be dates
(YYYY-MM-DD). A schema may be gated on a `type` value, so only the vault's key
note type is checked and its other note types are left free. A field is checked
only when a note actually declares it; a note with no frontmatter is skipped.

The parser is stdlib-only and handles the flat "key: value" frontmatter these
vaults use, so CI needs no third-party YAML dependency.

testing/ is excluded (generated content, covered by its own answer-key gate).

Usage:
    python3 validate_frontmatter.py
    python3 validate_frontmatter.py roles/student

Exit 0 if all frontmatter validates; 1 otherwise.
"""

import os
import re
import sys

DEFAULT_ROOTS = ["methodologies", "roles"]
EXCLUDE_DIRS = {"testing", "_local", ".git", "node_modules", ".github"}

_FM_RE = re.compile(r"^---\n(.*?)\n---", re.S)
_KV_RE = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# Per-vault schema registry, keyed by a path fragment (the vault folder).
#   gate_type: if set, only notes whose `type` equals it are checked; if None,
#              every note in the vault with the listed fields is checked.
#   enums:     field -> allowed value set (checked only when the field is present).
#   dates:     fields that must match YYYY-MM-DD when present.
SCHEMAS = {
    "methodologies/gtd/": {
        "gate_type": None,
        "enums": {
            "type": {"action", "project", "reference"},
            "status": {"inbox", "next", "waiting", "someday", "done"},
        },
        "dates": ["due"],
    },
    "roles/student/": {
        "gate_type": "assignment",
        "enums": {"status": {"todo", "in-progress", "submitted", "graded"}},
        "dates": ["due"],
    },
    "roles/writer/": {
        "gate_type": "scene",
        "enums": {"status": {"outline", "draft", "revised", "final"}},
        "dates": [],
    },
    "roles/researcher/": {
        "gate_type": "literature",
        "enums": {"status": {"to-read", "reading", "read"}},
        "dates": [],
    },
    "roles/software-developer/": {
        "gate_type": "adr",
        "enums": {"status": {"proposed", "accepted", "superseded", "rejected"}},
        "dates": ["date"],
    },
}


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


def schema_for(path):
    """Return the schema whose key path fragment is in this note's path, or None."""
    norm = path.replace("\\", "/")
    for key, schema in SCHEMAS.items():
        if key in norm:
            return schema
    return None


def validate(fm, schema):
    """Return a list of schema-violation messages for one note."""
    gate = schema.get("gate_type")
    if gate is not None and fm.get("type") != gate:
        return []  # not the vault's key note type; leave it free
    errs = []
    for field, allowed in schema.get("enums", {}).items():
        value = fm.get(field)
        if value not in (None, "") and value not in allowed:
            errs.append(f"{field} '{value}' not in {sorted(allowed)}")
    for field in schema.get("dates", []):
        value = fm.get(field)
        if value and not _DATE_RE.match(value):
            errs.append(f"{field} '{value}' is not YYYY-MM-DD")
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
        schema = schema_for(path)
        if schema is None:
            continue
        with open(path, encoding="utf-8") as fh:
            fm = parse_frontmatter(fh.read())
        if fm is None:
            continue
        checked += 1
        for err in validate(fm, schema):
            bad += 1
            print(f"{path}: {err}")
    print()
    if bad:
        print(f"FAIL: {bad} frontmatter schema violation(s).")
        return 1
    print(f"PASS: frontmatter valid across {checked} schema-governed note(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

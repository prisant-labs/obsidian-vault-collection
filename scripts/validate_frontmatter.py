#!/usr/bin/env python3
"""
validate_frontmatter.py

Typed-frontmatter schema gate for the authored vault families. Validates note
frontmatter against a per-vault schema registry.

Each authored vault that declares a typed key note type registers a schema here
(E-02 decision Q2 for methodologies; E-03 baseline AC-7 for roles). A schema
lists the allowed values for enum fields, the fields that must be dates
(YYYY-MM-DD), and the fields a governed key note must carry. A schema may be
gated on a `type` value, so only the vault's key note type is checked and its
other note types are left free. Enum and date fields are checked only when a
note declares them; a note with no frontmatter is skipped. On a gated key note
the `required` fields must be present, so a typed-but-empty note cannot pass and
then silently drop out of the vault's saved views. A note that omits the gate
`type` entirely is treated as a non-key note and left free: the gate governs
notes that declare the key type, not folder membership.

The parser is stdlib-only and handles the flat "key: value" frontmatter these
vaults use, so CI needs no third-party YAML dependency.

testing-vaults/ is excluded (generated content, covered by its own answer-key gate).

Usage:
    python3 validate_frontmatter.py
    python3 validate_frontmatter.py role-vaults/student

Exit 0 if all frontmatter validates; 1 otherwise.
"""

import os
import re
import sys

DEFAULT_ROOTS = ["methodology-vaults", "role-vaults"]
EXCLUDE_DIRS = {"testing-vaults", "_local", ".git", "node_modules", ".github"}

_FM_RE = re.compile(r"^---\n(.*?)\n---", re.S)
_KV_RE = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# Per-vault schema registry, keyed by a path fragment (the vault folder).
#   gate_type: if set, only notes whose `type` equals it are checked; if None,
#              every note in the vault with the listed fields is checked.
#   enums:     field -> allowed value set (checked only when the field is present).
#   dates:     fields that must match YYYY-MM-DD when present.
#   required:  fields a gated key note must carry (enforced on the key type only).
SCHEMAS = {
    "methodology-vaults/gtd/": {
        "gate_type": None,
        "enums": {
            "type": {"action", "project", "reference"},
            "status": {"inbox", "next", "waiting", "someday", "done"},
        },
        "dates": ["due"],
    },
    "role-vaults/student/": {
        "gate_type": "assignment",
        "enums": {"status": {"todo", "in-progress", "submitted", "graded"}},
        "dates": ["due"],
        "required": ["status"],
    },
    "role-vaults/writer/": {
        "gate_type": "scene",
        "enums": {"status": {"outline", "draft", "revised", "final"}},
        "dates": [],
        "required": ["status"],
    },
    "role-vaults/researcher/": {
        "gate_type": "literature",
        "enums": {"status": {"to-read", "reading", "read"}},
        "dates": [],
        "required": ["status"],
    },
    "role-vaults/software-developer/": {
        "gate_type": "adr",
        "enums": {"status": {"proposed", "accepted", "superseded", "rejected"}},
        "dates": ["date"],
        "required": ["status", "date"],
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
    # A gated key note must actually carry its key fields, so a typed-but-empty
    # note cannot pass validation and then silently drop out of the saved views.
    if gate is not None:
        for field in schema.get("required", []):
            if not fm.get(field):
                errs.append(f"missing required field '{field}' for a '{gate}' note")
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

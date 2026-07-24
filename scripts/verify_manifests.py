#!/usr/bin/env python3
"""
verify_manifests.py

Answer-key assertion for the scale testing vaults (E-01 AC-7).

For each vault under the testing root this recomputes the manifest.json fields
from the vault's committed content and fails if any field disagrees. It does not
reimplement the parsing rules: it imports the census and manifest builders from
generate_tester_vaults.py, so the generator stays the single source of truth for
what a "tag", a "note", and a "link" are. A mismatch therefore means the
committed content and the committed answer key have drifted apart: a hand-edit
that bypassed the generator, or a manifest that was not regenerated with its
vault.

This is distinct from the reproducibility gate (AC-8), which regenerates the
vaults from seed and diffs the bytes. This script checks content-against-key;
that one checks generator-against-content. Both run in CI.

Usage:
    python3 verify_manifests.py                       # verify all scale-* under testing-vaults/
    python3 verify_manifests.py --root testing-vaults # explicit root
    python3 verify_manifests.py testing-vaults/scale-20 ...  # verify only these vault dirs
    python3 verify_manifests.py --seed 2026           # base seed the vaults were built with

Exit code 0 if every checked vault matches its manifest; 1 otherwise.
"""

import os
import sys
import json
import argparse

# Import the generator so the counting rules are shared, never duplicated. The
# path insert makes the import work regardless of the caller's cwd.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generate_tester_vaults as gen


# The manifest keys this verifier reconstructs and compares. Kept explicit so a
# new manifest field fails loudly here until the verifier is taught about it.
MANIFEST_KEYS = (
    "noteCount", "expectedTagCount", "rawRegexTagCount", "linkCount",
    "seed", "generatorVersion", "configHash", "vaultVersion",
)


def vault_size(name):
    """Parse the note-count tier from a 'scale-<N>' folder name."""
    try:
        return int(name.rsplit("-", 1)[1])
    except (IndexError, ValueError):
        return None


def expected_manifest(root, size, base_seed):
    """Rebuild the manifest the committed content should produce.

    tier_seed mirrors generate_vault (base_seed + size). Deriving it here rather
    than reading it from the committed manifest means the seed field is verified
    too, not assumed."""
    tier_seed = base_seed + size
    stats = gen.census_vault(root)
    return gen.build_manifest(size, tier_seed, stats)


def load_committed(root):
    """Return (manifest_dict, error). error is None on success."""
    path = os.path.join(root, "manifest.json")
    if not os.path.isfile(path):
        return None, f"no manifest.json in {root}"
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh), None
    except (OSError, json.JSONDecodeError) as exc:
        return None, f"could not read {path}: {exc}"


def diff_manifest(expected, committed):
    """Return a list of (field, recomputed, committed) for every disagreement."""
    diffs = []
    for key in MANIFEST_KEYS:
        exp = expected.get(key)
        got = committed.get(key)
        if exp != got:
            diffs.append((key, exp, got))
    # Surface unexpected extra keys in the committed manifest too.
    for key in committed:
        if key not in MANIFEST_KEYS:
            diffs.append((key, "(not a known field)", committed[key]))
    return diffs


def discover_vaults(root):
    """All immediate scale-* subdirectories of root, sorted."""
    if not os.path.isdir(root):
        return []
    out = []
    for name in sorted(os.listdir(root)):
        full = os.path.join(root, name)
        if os.path.isdir(full) and name.startswith("scale-"):
            out.append(full)
    return out


def verify_vault(root, base_seed):
    """Verify one vault. Returns (ok, message)."""
    name = os.path.basename(os.path.normpath(root))
    size = vault_size(name)
    if size is None:
        return False, f"{name}: cannot parse tier size from folder name"
    committed, err = load_committed(root)
    if err:
        return False, f"{name}: {err}"
    expected = expected_manifest(root, size, base_seed)
    diffs = diff_manifest(expected, committed)
    if not diffs:
        return True, (f"{name}: OK ({committed['noteCount']} notes, "
                      f"{committed['expectedTagCount']} expected / "
                      f"{committed['rawRegexTagCount']} raw tags, "
                      f"{committed['linkCount']} links)")
    lines = [f"{name}: MISMATCH"]
    for field, exp, got in diffs:
        lines.append(f"    {field}: manifest={got!r} recomputed={exp!r}")
    return False, "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(
        description="Assert scale testing vaults against their manifest.json answer keys.")
    ap.add_argument("vaults", nargs="*",
                    help="Specific vault dirs to check (default: all scale-* under --root)")
    ap.add_argument("--root", default="testing-vaults", help="Testing root to scan (default: testing-vaults/)")
    ap.add_argument("--seed", type=int, default=2026,
                    help="Base seed the vaults were generated with (default: 2026)")
    args = ap.parse_args()

    targets = args.vaults or discover_vaults(args.root)
    if not targets:
        print(f"verify_manifests: no vaults found under {args.root!r}", file=sys.stderr)
        return 1

    all_ok = True
    for root in targets:
        ok, msg = verify_vault(root, args.seed)
        print(msg)
        all_ok = all_ok and ok

    print()
    if all_ok:
        print(f"PASS: {len(targets)} vault(s) match their manifests.")
        return 0
    print("FAIL: at least one vault does not match its manifest.")
    return 1


if __name__ == "__main__":
    sys.exit(main())

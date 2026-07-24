#!/usr/bin/env python3
"""
generate_tester_vaults.py

Deterministic generator for synthetic Obsidian vaults used to test
tag-curation (and general) plugins. Produces tiered vaults sized by note
count, each packed with deliberate tag edge cases plus a per-vault README.

Usage:
    python3 generate_tester_vaults.py                 # builds all four tiers into testing-vaults/
    python3 generate_tester_vaults.py --sizes 20 200  # builds only those tiers
    python3 generate_tester_vaults.py --out ./out     # custom output root
    python3 generate_tester_vaults.py --seed 123      # custom RNG seed
    python3 generate_tester_vaults.py --zip           # also zip each vault

Each tier is written to <out>/scale-<size>/ (default <out> is testing-vaults/).
"""

import os
import re
import sys
import json
import random
import shutil
import hashlib
import zipfile
import argparse
import datetime
from collections import Counter

# Version of this generator. Bump on any change that alters generated output or
# the manifest schema. Recorded in each vault's manifest.json as generatorVersion.
GENERATOR_VERSION = "1.0.2"

# SemVer of the generated vaults themselves. Recorded as vaultVersion and used
# to name release zips (testing-<tier>-v<vaultVersion>.zip).
VAULT_VERSION = "0.1.0"

# Human-facing release date stamped into each vault's README. A fixed constant
# (never today's date) so regeneration stays byte-identical. Update at release time.
VAULT_RELEASE_DATE = "2026-07-21"

# --------------------------------------------------------------------------
# Tag pools: each list targets a specific edge case a tag parser must handle.
# --------------------------------------------------------------------------

# Deep hierarchical tags (up to 4 levels). Tests nested-tag handling.
HIER = [
    "project/active/2025", "project/active/2024", "project/onhold",
    "project/archived/legacy", "area/health/fitness/strength",
    "area/health/fitness/cardio", "area/health/diet/keto",
    "area/finance/budget/monthly", "area/finance/investing/etf",
    "area/home/automation/esphome", "area/home/automation/homeassistant",
    "status/inprogress/blocked", "status/inprogress/review",
    "status/done/shipped", "status/backlog/icebox", "topic/ai/llm/local",
    "topic/ai/llm/api", "topic/ai/agents/skills", "topic/dnd/campaign/session",
    "topic/theology/israel", "type/note/permanent", "type/note/fleeting",
    "type/note/literature", "priority/p1/urgent", "priority/p2",
    "priority/p3/someday",
]

# Ordinary clean tags. The "normal" baseline.
CLEAN = ["reference", "idea", "todo", "personal", "work", "research", "review"]

# Misspelled tags (incl. misspelled hierarchical). Tests fuzzy/typo detection.
MISSPELLED = [
    "recieve", "seperate", "definately", "occured", "refered", "documantation",
    "permanant", "neccessary", "begining", "writting", "managment",
    "developement", "buisness", "calender", "enviroment", "existance",
    "maintainance", "occurence", "priviledge", "publically", "recomend",
    "refrence", "researh", "resoures", "stratagy", "succesful", "tomorow",
    "untill", "wierd", "acommodate", "projcet/active", "aera/health",
    "topci/ai/llm", "stauts/done",
]

# Unicode / accented tags. Tests non-ASCII handling.
UNICODE = ["café", "naïve", "日本語", "über", "señor"]

# Pure numeric "tags". NOTE: Obsidian does NOT treat purely numeric #tokens as
# tags, but naive regex parsers often do. Deliberate false-positive bait.
NUMERIC = ["2024", "2025", "42", "007", "100", "1", "13", "404", "500", "1000", "3", "0"]

# Single-character tags. Edge of validity (#a is valid, #1 is not in Obsidian).
SINGLE_CHAR = list("abcxyzqEZ") + ["1", "5", "9", "_", "x", "A"]

# URL fragment lines. The "#frag" in a URL must NOT be parsed as a tag.
URL_LINES = [
    "Plain URL: https://example.com/docs#installation (the #installation here is a fragment, not a tag).",
    "Wiki link: https://en.wikipedia.org/wiki/Color#Hexadecimal and https://obsidian.md/help#tags",
    "Markdown link: [Docs](https://site.dev/guide#section-3) and [API](https://api.io/v1#auth).",
    "Single-page app route: https://app.example.com/#/dashboard#panel (all fragments).",
    "Mixed real + URL: see #project/active discussed at https://github.com/user/repo#readme today.",
    "Inside a code span: `curl https://x.com/page#frag` should be ignored by the parser.",
]

HOT_TAG = "daily"  # high-frequency tag carried by all daily notes


def hex_color():
    return "".join(random.choice("0123456789ABCDEF") for _ in range(6))


def build_hex_pools(n_valid=120, n_numeric=30):
    """Valid hex tags contain at least one A-F letter (so Obsidian accepts them);
    all-digit hex strings are kept separate as false-positive bait."""
    valid, seen = [], set()
    while len(valid) < n_valid:
        h = hex_color()
        if h in seen:
            continue
        seen.add(h)
        if any(c in "ABCDEF" for c in h):
            valid.append(h)
    numeric_only = ["".join(random.choice("0123456789") for _ in range(6)) for _ in range(n_numeric)]
    return valid, numeric_only


# --------------------------------------------------------------------------
# Folder structure. Scales the same shape across every tier so a plugin can be
# tested at every size against identical organization (incl. deep nesting).
# --------------------------------------------------------------------------

TOP = [
    "00-Inbox", "01-Projects", "02-Areas", "03-Resources", "04-Daily",
    "05-Meetings", "06-Literature", "07-People", "08-Archive", "09-EdgeCases",
    "Misc and Junk",
]
SUB = {
    "01-Projects": ["Active", "OnHold", "Archived", "Active/2024", "Active/2025", "Active/2026"],
    "02-Areas": ["Health/Fitness", "Health/Diet", "Finance/Budget", "Finance/Investing",
                 "Home/Automation", "Home/Maintenance", "Learning/Languages"],
    "03-Resources": ["Books", "Articles", "Tools", "Tools/CLI", "Tools/Apps",
                     "Snippets/Python", "Snippets/JS", "Snippets/Rust"],
    "06-Literature": ["Papers", "Highlights", "Quotes", "Papers/2024", "Papers/2025"],
    "07-People": ["Team", "Family", "Network", "Network/Conferences"],
    "08-Archive": ["2021", "2022", "2023", "2024", "2023/Q1", "2023/Q2", "2022/Q3"],
    "09-EdgeCases": ["hex", "numeric", "single-char", "urls", "orphans"],
}
DEEP = [
    "03-Resources/Snippets/Python/utils/string/format/helpers",
    "02-Areas/Home/Automation/esphome/sensors/power/calibration",
    "08-Archive/2021/deep/nested/legacy/import",
]

# Lorem-ish sentence fragments to give notes more body without external deps.
FILLER = [
    "This note captures working thoughts and links out to related material.",
    "The structure here mirrors how an imported vault tends to accumulate cruft over time.",
    "Several tags below are intentionally malformed to exercise the parser.",
    "Cross-references and inline tags appear in the body as well as the frontmatter.",
    "Context: this is synthetic test data, safe to delete or mutate freely.",
    "Where relevant, hierarchical tags express a small taxonomy of status and topic.",
    "Edge cases are concentrated so a curation pass has something to find.",
    "Numbers, hex codes, and URL fragments are sprinkled in as false-positive bait.",
    "A real vault would interleave these with genuine prose; this approximates that.",
    "Indexing, backlinks, and graph density all respond to the patterns encoded here.",
]


def frontmatter(tags):
    return "\n".join(["---", "tags:"] + [f"  - {t}" for t in tags] + ["---"])


def pick_tags(hexv):
    """Assemble a probabilistic mix of tag types for one note."""
    t = random.sample(HIER, random.randint(0, 3)) + random.sample(CLEAN, random.randint(0, 2))
    if random.random() < 0.30:
        t += random.sample(MISSPELLED, random.randint(1, 2))
    if random.random() < 0.08:
        t += random.sample(UNICODE, 1)
    if random.random() < 0.10:
        t += random.sample(hexv, random.randint(1, 2))
    if random.random() < 0.06:
        t += random.sample(NUMERIC, 1)
    if random.random() < 0.06:
        t += random.sample(SINGLE_CHAR, 1)
    return t


def note_body(title, hexv, extra=None):
    """Richer body: a heading, several filler paragraphs, an inline-tag line,
    a links line, and any category-specific extra lines."""
    paras = random.sample(FILLER, random.randint(3, 5))
    inline = " ".join(f"#{x}" for x in random.sample(HIER + CLEAN, random.randint(1, 4)))
    lines = [f"# {title}", ""]
    for p in paras:
        lines += [p, ""]
    lines += [f"Inline tags: {inline}", ""]
    lines += [f"Mentions #{HOT_TAG} and a stray #{random.choice(CLEAN)} reference.", ""]
    lines += ["## Related", f"- See also [[{title}-related]]",
              f"- Color sample for theming: `#{random.choice(hexv)}`", ""]
    if extra:
        lines += extra + [""]
    return "\n".join(lines)


def write_note(path, title, tags, hexv, extra=None):
    content = frontmatter(tags) + "\n\n" + note_body(title, hexv, extra) + "\n"
    # newline="\n" forces LF on every platform so regeneration stays byte-identical.
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


def build_folders(root):
    paths = list(TOP)
    for t, subs in SUB.items():
        for s in subs:
            paths.append(f"{t}/{s}")
    paths += DEEP + ["06-Templates", "_attachments"]
    for p in paths:
        os.makedirs(os.path.join(root, p), exist_ok=True)
    return paths


def allocate(target):
    """Split a note budget across special categories, scaled to the tier.
    Returns a dict of category -> count, with 'standard' taking the remainder."""
    # proportions tuned so even the 20-note tier shows every category at least once
    daily = max(2, round(target * 0.12))
    hexn = max(2, round(target * 0.10))
    numeric = max(1, round(target * 0.05))
    single = max(1, round(target * 0.05))
    url = max(1, round(target * 0.06))
    orphan = max(2, round(target * 0.12))
    special = daily + hexn + numeric + single + url + orphan
    standard = max(1, target - special)
    return dict(standard=standard, daily=daily, hex=hexn, numeric=numeric,
                single=single, url=url, orphan=orphan)


ORPHAN_WORDS = [
    "zephyr", "quokka", "basalt", "nimbus", "cobalt", "verdigris", "saffron",
    "marl", "yarrow", "tundra", "gambit", "plinth", "scupper", "wadi", "oryx",
    "fjord", "glyph", "kelp", "mauve", "onyx", "plume", "quartz", "rune",
    "silt", "thorn", "umbra", "vellum", "wisp", "xebec", "yawl", "zircon",
    "aria", "brume", "cairn", "dell", "eddy", "frost", "gorse", "heath", "ivy",
]


def generate_vault(target, out_root, seed):
    """Generate one vault of `target` notes under out_root/scale-<target>."""
    tier_seed = seed + target  # per-tier seed keeps tiers independent yet reproducible
    random.seed(tier_seed)
    name = f"scale-{target}"
    root = os.path.join(out_root, name)
    if os.path.exists(root):
        shutil.rmtree(root)
    paths = build_folders(root)
    hexv, hexn = build_hex_pools()

    content_folders = [p for p in paths
                       if not p.startswith("_") and p != "06-Templates"
                       and not p.startswith("09-EdgeCases") and "Misc" not in p]

    alloc = allocate(target)
    count = 0

    # --- standard notes spread across content folders ---
    if content_folders:
        per = max(1, alloc["standard"] // len(content_folders))
        for f in content_folders:
            for i in range(per):
                if count >= alloc["standard"]:
                    break
                title = f"{os.path.basename(f) or 'note'}-{i:04d}"
                write_note(os.path.join(root, f, f"{title}.md"), title, pick_tags(hexv), hexv)
                count += 1
        while count < alloc["standard"]:
            f = random.choice(content_folders)
            write_note(os.path.join(root, f, f"extra-{count:05d}.md"),
                       f"Extra {count}", pick_tags(hexv), hexv)
            count += 1

    # --- daily notes (high-frequency #daily) ---
    base = datetime.date(2020, 1, 1)
    for d in range(alloc["daily"]):
        day = (base + datetime.timedelta(days=d)).isoformat()
        write_note(os.path.join(root, "04-Daily", f"{day}.md"),
                   f"Daily {day}", [HOT_TAG, random.choice(CLEAN)], hexv)
        count += 1

    # --- hex-color notes ---
    for i in range(alloc["hex"]):
        write_note(
            os.path.join(root, "09-EdgeCases/hex", f"hex-{i:05d}.md"),
            f"Palette {i}", random.sample(hexv, random.randint(2, 5)), hexv,
            extra=[
                "Inline hex tags: " + " ".join(f"#{h}" for h in random.sample(hexv, 3)),
                f"All-digit hex (invalid as an Obsidian tag): #{random.choice(hexn)}",
                f"CSS context that should NOT parse as a tag: `color:#{random.choice(hexv)};`",
            ])
        count += 1

    # --- pure-numeric notes ---
    for i in range(alloc["numeric"]):
        write_note(
            os.path.join(root, "09-EdgeCases/numeric", f"num-{i:05d}.md"),
            f"Numeric {i}", random.sample(NUMERIC, random.randint(2, 4)) + ["reference"], hexv,
            extra=[
                "Pure numeric inline (Obsidian ignores these): "
                + " ".join(f"#{n}" for n in random.sample(NUMERIC, 3)),
                "Compare valid #v2024 / #year-2024 against invalid #2024.",
            ])
        count += 1

    # --- single-char notes ---
    for i in range(alloc["single"]):
        write_note(
            os.path.join(root, "09-EdgeCases/single-char", f"sc-{i:05d}.md"),
            f"Single {i}", random.sample(SINGLE_CHAR, random.randint(3, 6)), hexv,
            extra=["Inline single-char tags: " + " ".join(f"#{c}" for c in random.sample(SINGLE_CHAR, 4))])
        count += 1

    # --- URL-fragment notes ---
    for i in range(alloc["url"]):
        write_note(
            os.path.join(root, "09-EdgeCases/urls", f"url-{i:05d}.md"),
            f"URL fragments {i}", ["reference", "topic/ai/llm/api"], hexv,
            extra=random.sample(URL_LINES, random.randint(3, len(URL_LINES)))
            + [f"Trailing genuine tag #status/done and a hex #{random.choice(hexv)}."])
        count += 1

    # --- orphan notes (each tag unique to one note) ---
    for i in range(alloc["orphan"]):
        tag = f"orphan-{ORPHAN_WORDS[i % len(ORPHAN_WORDS)]}-{i:05d}"
        write_note(
            os.path.join(root, "09-EdgeCases/orphans", f"orphan-{i:05d}.md"),
            f"Orphan {i}", [tag], hexv,
            extra=[f"Unique tag #{tag} appears in exactly one note."])
        count += 1

    # --- a template (curation plugins usually exclude these) ---
    with open(os.path.join(root, "06-Templates", "note-template.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("---\ntags:\n  - {{tag}}\n---\n\n# {{title}}\n\n#template\n")

    stats = census_vault(root)
    manifest = write_manifest(root, target, tier_seed, stats)
    write_readme(root, name, target, alloc, paths, stats, manifest)
    return name, root, count, stats, manifest


# --------------------------------------------------------------------------
# Census + answer-key manifest.
#
# The census is the single source of truth for the four counted manifest fields
# and for the README stats. It is deliberately reused by CI (verify_manifests.py
# imports these functions rather than reimplementing them), so the definitions
# here ARE the schema. Two files are excluded from the census by name:
#   - note-template.md: a template scaffold, not a real note.
#   - README.md: the vault's own generated documentation, not a note. It is also
#     written AFTER the census runs, so excluding it by name keeps the
#     generator-time count equal to the verify-time count (when README exists).
# --------------------------------------------------------------------------

CENSUS_EXCLUDE = {"note-template.md", "README.md"}

# Frontmatter block and its list items ("  - tag").
_FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---", re.S)
_FRONTMATTER_TAG_RE = re.compile(r"-\s+([\w/\-]+)")
# Obsidian-faithful inline tag: "#tag" NOT glued to a preceding non-space char.
# The negative lookbehind drops URL fragments (docs#frag) and code-span fragments
# (color:#fff), which is how Obsidian itself avoids parsing them as tags.
_INLINE_TAG_RE = re.compile(r"(?<!\S)#([\w/\-]+)")
# Naive tag: any "#token", including the deliberate false positives.
_NAIVE_TAG_RE = re.compile(r"#([\w/\-]+)")
# Inline code spans, stripped before inline-tag matching so code fragments cannot
# register as tags even if a future body places one after whitespace.
_CODE_SPAN_RE = re.compile(r"`[^`\n]*`")
# Wikilink target: the text inside [[ ]].
_WIKILINK_RE = re.compile(r"\[\[([^\]\n]+?)\]\]")


def _registers_as_tag(token):
    """Obsidian rule: a tag must contain at least one non-numerical character.
    So #2024 and all-digit hex like #123456 do NOT register, while #FF5733 and
    #a DO. Any letter, '/', '-', '_' or non-ASCII char counts as non-numerical."""
    return any(not ch.isdigit() for ch in token)


def census_vault(root):
    """Walk the vault deterministically and compute every derived statistic.

    Returns a dict:
      note_count   - number of .md notes (excludes note-template.md, README.md).
      link_count   - total [[wikilink]] occurrences across those notes.
      display      - Counter of README-facing tokens: frontmatter tags plus
                     Obsidian-faithful inline tags (glued URL/code fragments
                     excluded). Used for README stats and for expectedTagCount.
      raw          - set of naive-regex tokens (frontmatter tags plus every
                     "#token" in bodies, including deliberate false positives).
    """
    display = Counter()
    raw = set()
    note_count = 0
    link_count = 0
    # Sorting dirs and files makes traversal order stable across platforms, so
    # most_common tie-breaks resolve identically everywhere.
    for dp, dirs, files in os.walk(root):
        dirs.sort()
        for fn in sorted(files):
            if not fn.endswith(".md") or fn in CENSUS_EXCLUDE:
                continue
            note_count += 1
            with open(os.path.join(dp, fn), encoding="utf-8") as fh:
                txt = fh.read()
            fm = _FRONTMATTER_RE.search(txt)
            if fm:
                for m in _FRONTMATTER_TAG_RE.findall(fm.group(1)):
                    display[m] += 1
                    raw.add(m)
                body = txt[fm.end():]
            else:
                body = txt
            code_stripped = _CODE_SPAN_RE.sub(" ", body)
            for m in _INLINE_TAG_RE.findall(code_stripped):
                display[m] += 1
            for m in _NAIVE_TAG_RE.findall(body):
                raw.add(m)
            link_count += len(_WIKILINK_RE.findall(body))
    return dict(display=display, raw=raw, note_count=note_count, link_count=link_count)


def generation_config(size, tier_seed):
    """Stable, JSON-serializable view of everything that affects generated output.
    Serialized and hashed into the manifest configHash so a change in generation
    parameters is detectable independent of the generatorVersion string."""
    return {
        "generatorVersion": GENERATOR_VERSION,
        "seed": tier_seed,
        "size": size,
        "structure": {
            "TOP": TOP,
            "SUB": SUB,
            "DEEP": DEEP,
            "HIER": HIER,
            "CLEAN": CLEAN,
            "MISSPELLED": MISSPELLED,
            "UNICODE": UNICODE,
            "NUMERIC": NUMERIC,
            "SINGLE_CHAR": SINGLE_CHAR,
            "URL_LINES": URL_LINES,
            "FILLER": FILLER,
            "ORPHAN_WORDS": ORPHAN_WORDS,
            "HOT_TAG": HOT_TAG,
            "hex_pool": {"n_valid": 120, "n_numeric": 30},
        },
    }


def config_hash(size, tier_seed):
    """sha256 hex of the stable, sorted serialization of the generation config."""
    blob = json.dumps(generation_config(size, tier_seed),
                      sort_keys=True, ensure_ascii=True, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def build_manifest(size, tier_seed, stats):
    """Assemble the answer-key manifest dict from a census result."""
    expected = {t for t in stats["display"] if _registers_as_tag(t)}
    return {
        "noteCount": stats["note_count"],
        "expectedTagCount": len(expected),
        "rawRegexTagCount": len(stats["raw"]),
        "linkCount": stats["link_count"],
        "seed": tier_seed,
        "generatorVersion": GENERATOR_VERSION,
        "configHash": config_hash(size, tier_seed),
        "vaultVersion": VAULT_VERSION,
    }


def write_manifest(root, size, tier_seed, stats):
    """Write manifest.json (LF, sorted keys) and return the manifest dict."""
    manifest = build_manifest(size, tier_seed, stats)
    with open(os.path.join(root, "manifest.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(manifest, indent=2, ensure_ascii=True, sort_keys=True) + "\n")
    return manifest


def write_readme(root, name, target, alloc, paths, stats, manifest):
    tc = stats["display"]
    valid_hex = sum(1 for t in tc if len(t) == 6 and all(c in "0123456789ABCDEFabcdef" for c in t) and any(c.isalpha() for c in t))
    hier = sum(1 for t in tc if "/" in t)
    numeric = sum(1 for t in tc if t.isdigit())
    single = sum(1 for t in tc if len(t) == 1)
    # Deterministic tie-break: sort by descending count, then token, so equal
    # counts never swap positions based on filesystem walk order.
    top = sorted(tc.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    top_str = ", ".join(f"#{k} ({v})" for k, v in top)

    readme = f"""# {name}

Synthetic Obsidian vault sized at ~{target} notes, built to test tag-curation
(and general) plugins. Part of the tiered scale testing vaults (20 / 200 / 2000 / 20000).

## What this vault is
This is deterministic, synthetic content: not real notes. It exists so a plugin
(especially a tag-parsing or tag-curation plugin) has a fixed, known input to run
against, with a machine-readable answer key in manifest.json. Every file here is
output of scripts/generate_tester_vaults.py; nothing is hand-authored, and the
vault is regenerated rather than edited.

## At a glance
- Target note count: ~{target}
- Notes (excludes template and this README): {manifest['noteCount']}
- Folders: {len(paths)} (including deep nesting)
- Expected tag count (Obsidian metadataCache semantics): {manifest['expectedTagCount']}
- Raw regex tag count (naive scan, incl. false positives): {manifest['rawRegexTagCount']}
- Wikilinks (total): {manifest['linkCount']}
- Unique display tokens (frontmatter + inline, no glued fragments): {len(tc)}
- Hierarchical tag tokens present: {hier}
- Valid hex-color tags present: {valid_hex}
- Pure-numeric tokens present: {numeric}
- Single-character tokens present: {single}
- Most frequent tags: {top_str}

## Scaffolding and folder overview
The same folder shape is used at every scale tier, so a given relative path means
the same thing at 20 notes and at 20000.
- 00-Inbox, 01-Projects, 02-Areas, 03-Resources, 04-Daily, 05-Meetings,
  06-Literature, 07-People, 08-Archive: ordinary PARA-style content areas, with
  nested subfolders and a few deliberately deep paths.
- 06-Templates: a single template note that curation tools are expected to exclude.
- 09-EdgeCases: the tag-parsing edge cases, in five subfolders - hex, numeric,
  single-char, urls, orphans.
- Misc and Junk, _attachments: catch-all and attachment folders a real vault grows.

## Note composition
Each note has YAML frontmatter tags plus a richer body: a heading, 3-5
paragraphs of filler, an inline-tag line, a links section, and a hex color
sample. Roughly 30% of notes also carry a misspelled tag.

## Allocation (approximate, this tier)
- Standard notes: {alloc['standard']}
- Daily notes (carry high-frequency #daily): {alloc['daily']}
- Hex-color notes (09-EdgeCases/hex): {alloc['hex']}
- Pure-numeric notes (09-EdgeCases/numeric): {alloc['numeric']}
- Single-char notes (09-EdgeCases/single-char): {alloc['single']}
- URL-fragment notes (09-EdgeCases/urls): {alloc['url']}
- Orphan-tag notes (09-EdgeCases/orphans): {alloc['orphan']}

## Tag edge cases included
- Hierarchical tags up to 4 levels: project/active/2025, area/health/fitness/strength, topic/ai/llm/local, status/inprogress/blocked
- Misspelled tags: recieve, seperate, definately, maintainance, plus misspelled hierarchical (projcet/active, aera/health, topci/ai/llm)
- Hex-color tags: valid (#FF5733), 3-char shorthand attempts, all-digit hex (invalid in Obsidian), and CSS-context colors that should NOT parse
- Pure numeric tags (#2024, #42, #404): Obsidian ignores these, but naive regex parsers catch them
- Single-character tags (#a, #x, #1, #_)
- URL # fragments (plain, markdown links, code spans) as false-positive bait
- Orphan tags: each used in exactly one note
- A template note in 06-Templates/ that curation tools usually exclude

## How to use it
- Open as a vault: in Obsidian choose "Open folder as vault" and select this
  folder. Larger tiers take longer to index on first open.
- Pull just this folder with degit, without cloning the whole repository:
  `npx degit prisant-labs/obsidian-vault-collection/testing-vaults/{name}`
- Or download the release zip `testing-vaults-{name}-v{manifest['vaultVersion']}.zip`
  from the GitHub Release and unzip it; it unpacks straight to this vault folder.

## Context primer and parser caveat
This vault deliberately plants tokens on both sides of Obsidian's tag rule. In
Obsidian, a tag must contain at least one non-numerical character: purely numeric
tags (#2024) and all-digit hex (#123456) do NOT register, while hex-with-letters
(#FF5733) and single chars (#a) DO. URL fragments (docs#installation) and code
spans (`color:#fff`) are not tags either. manifest.json records both counts:
expectedTagCount (what Obsidian's metadataCache registers) and rawRegexTagCount
(what a naive #token scan matches). Assert your plugin against expectedTagCount;
the gap between the two is exactly the false positives this vault plants.

Source note: the Obsidian tag rule stated above is drawn from Obsidian Help and
recorded in this project's verified-facts table; it is not asserted from memory.
The counts in this README and in manifest.json are computed by the generator and
recomputed by CI, so they stay honest against the content.

## Version and changelog
- vaultVersion: {manifest['vaultVersion']}
- generatorVersion: {manifest['generatorVersion']}
- Obsidian version tested against: not verified in-app (generated content) ({VAULT_RELEASE_DATE})

### {manifest['vaultVersion']} - {VAULT_RELEASE_DATE}
- Initial generated release of the {name} testing vault, including its
  manifest.json answer key (noteCount, expectedTagCount, rawRegexTagCount,
  linkCount, seed, generatorVersion, configHash, vaultVersion).

## Provenance
Generated deterministically by scripts/generate_tester_vaults.py at the pinned
base seed. The script is the source of truth; this vault is reproducible output.
Do not hand-edit: change the generator and regenerate.
"""
    with open(os.path.join(root, "README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(readme)


def zip_vault(root):
    zpath = root + ".zip"
    base = os.path.dirname(root)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
        for dp, _, files in os.walk(root):
            for fn in files:
                full = os.path.join(dp, fn)
                zf.write(full, os.path.relpath(full, base))
    return zpath


def main():
    ap = argparse.ArgumentParser(description="Generate tiered synthetic Obsidian test vaults.")
    ap.add_argument("--sizes", nargs="*", type=int, default=[20, 200, 2000, 20000],
                    help="Note-count tiers to generate (default: 20 200 2000 20000)")
    ap.add_argument("--out", default="testing-vaults", help="Output root directory (default: testing-vaults/)")
    ap.add_argument("--seed", type=int, default=2026, help="Base RNG seed (default: 2026)")
    ap.add_argument("--zip", action="store_true", help="Also zip each generated vault")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    for size in args.sizes:
        name, root, count, stats, manifest = generate_vault(size, args.out, args.seed)
        msg = (f"{name}: {manifest['noteCount']} notes, "
               f"expected {manifest['expectedTagCount']} / raw {manifest['rawRegexTagCount']} tags, "
               f"{manifest['linkCount']} links, seed {manifest['seed']}")
        if args.zip:
            zpath = zip_vault(root)
            mb = os.path.getsize(zpath) / 1e6
            msg += f", zipped {mb:.1f} MB"
        print(msg)


if __name__ == "__main__":
    main()

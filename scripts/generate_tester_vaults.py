#!/usr/bin/env python3
"""
generate_tester_vaults.py

Deterministic generator for synthetic Obsidian vaults used to test
tag-curation (and general) plugins. Produces tiered vaults sized by note
count, each packed with deliberate tag edge cases plus a per-vault README.

Usage:
    python3 generate_tester_vaults.py                 # builds all four tiers into testing/
    python3 generate_tester_vaults.py --sizes 20 200  # builds only those tiers
    python3 generate_tester_vaults.py --out ./out     # custom output root
    python3 generate_tester_vaults.py --seed 123      # custom RNG seed
    python3 generate_tester_vaults.py --zip           # also zip each vault

Each tier is written to <out>/scale-<size>/ (default <out> is testing/).
"""

import os
import sys
import random
import shutil
import zipfile
import argparse
import datetime
from collections import Counter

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
    with open(path, "w", encoding="utf-8") as fh:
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
    random.seed(seed + target)  # per-tier seed keeps tiers independent yet reproducible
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
    with open(os.path.join(root, "06-Templates", "note-template.md"), "w", encoding="utf-8") as fh:
        fh.write("---\ntags:\n  - {{tag}}\n---\n\n# {{title}}\n\n#template\n")

    stats = tag_census(root)
    write_readme(root, name, target, alloc, paths, stats)
    return name, root, count, stats


def tag_census(root):
    """Count tag tokens from frontmatter and inline body for the README stats."""
    import re
    tc = Counter()
    for dp, _, files in os.walk(root):
        for fn in files:
            if not fn.endswith(".md"):
                continue
            txt = open(os.path.join(dp, fn), encoding="utf-8").read()
            fm = re.search(r"^---\n(.*?)\n---", txt, re.S)
            if fm:
                for m in re.findall(r"-\s+([\w/\-]+)", fm.group(1)):
                    tc[m] += 1
            body = txt[fm.end():] if fm else txt
            for m in re.findall(r"(?<!\S)#([\w/\-]+)", body):
                tc[m] += 1
    return tc


def write_readme(root, name, target, alloc, paths, tc):
    valid_hex = sum(1 for t in tc if len(t) == 6 and all(c in "0123456789ABCDEFabcdef" for c in t) and any(c.isalpha() for c in t))
    hier = sum(1 for t in tc if "/" in t)
    numeric = sum(1 for t in tc if t.isdigit())
    single = sum(1 for t in tc if len(t) == 1)
    top = tc.most_common(3)
    top_str = ", ".join(f"#{k} ({v})" for k, v in top)

    readme = f"""# {name}

Synthetic Obsidian vault sized at ~{target} notes, built to test tag-curation
(and general) plugins. Part of the tiered scale testing vaults (20 / 200 / 2000 / 20000).

## At a glance
- Target note count: ~{target}
- Folders: {len(paths)} (including deep nesting)
- Unique tag tokens (incl. deliberate false positives): {len(tc)}
- Hierarchical tag tokens present: {hier}
- Valid hex-color tags present: {valid_hex}
- Pure-numeric tokens present: {numeric}
- Single-character tokens present: {single}
- Most frequent tags: {top_str}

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

## Important parser note
In Obsidian, purely numeric tags (#2024) and all-digit hex (#123456) do NOT
register as tags, while hex-with-letters (#FF5733) and single chars (#a) DO.
The unique-token count above includes intentional false positives so you can
verify whether your plugin matches Obsidian's metadata cache or its own regex.

## Usage
Unzip, then in Obsidian choose "Open folder as vault" and select this folder.
Larger tiers take longer to index on first open.

## Provenance
Generated deterministically by generate_tester_vaults.py (fixed seed). The
script is the source of truth; this vault is reproducible output.
"""
    with open(os.path.join(root, "README.md"), "w", encoding="utf-8") as fh:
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
    ap.add_argument("--out", default="testing", help="Output root directory (default: testing/)")
    ap.add_argument("--seed", type=int, default=2026, help="Base RNG seed (default: 2026)")
    ap.add_argument("--zip", action="store_true", help="Also zip each generated vault")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    for size in args.sizes:
        name, root, count, tc = generate_vault(size, args.out, args.seed)
        msg = f"{name}: {count} notes, {len(tc)} unique tag tokens"
        if args.zip:
            zpath = zip_vault(root)
            mb = os.path.getsize(zpath) / 1e6
            msg += f", zipped {mb:.1f} MB"
        print(msg)


if __name__ == "__main__":
    main()

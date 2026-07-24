# Authoring a New Vault

**Document type:** How-to (Diataxis). **Goal:** add a new vault to this collection, following the correct process for the vault family you are working with.

**Audience:** contributors extending the vault collection - either by adding content to the generated testing family, or by creating a hand-authored methodology or role vault.

---

## Choose your path

Three vault families live in this repository. They are built and maintained very differently, so the right process depends on which family you are adding to.

| Vault family | Location | Source of truth | Hand-authored? |
|---|---|---|---|
| Testing vaults | `testing-vaults/` | `scripts/generate_tester_vaults.py` | No. The generator writes every file. |
| Methodology vaults | `methodology-vaults/<slug>/` | The authored files | Yes. You write each note. |
| Role vaults | `role-vaults/<slug>/` | The authored files | Yes. You write each note. |

Pick the section that matches your work.

---

## Path 1 - Testing vault (generated)

### What a testing vault is

Testing vaults (never "fixtures") live under `testing-vaults/scale-<n>/`. Every file, every link, and every tag is written by `scripts/generate_tester_vaults.py`. You never hand-edit vault content. To change what a testing vault contains, you change the generator and regenerate.

Adding to the testing family means changing the generator to produce new content - new edge cases, a new tag pool, a new scale tier, or a new note shape - and confirming the output is correct by regenerating and inspecting the diff.

### Steps

**1. Read the generator first.**

Open [`scripts/generate_tester_vaults.py`](../../scripts/generate_tester_vaults.py). The top docstring describes usage and flags; the constants near the top define the tag pools, the scale-tier configuration, and the generator version. Understand the existing structure before changing it.

**2. Make your change.**

Edit the generator to produce the new content. Keep the change focused. One logical change per PR makes diffs readable and makes reproducibility failures easy to diagnose.

**3. Bump `GENERATOR_VERSION`.**

The constant `GENERATOR_VERSION` near the top of the generator must be incremented on any change that alters generated output or the manifest schema. It is recorded in each vault's `manifest.json` as `generatorVersion`, so reviewers and validators can confirm that vault content and its manifest came from the same generator run. Do not skip this step.

**4. Regenerate all tiers.**

```
python scripts/generate_tester_vaults.py
```

This writes to `testing-vaults/scale-<n>/` using the default seed (base 2026; per-tier seed is `base + size`). If you added a new tier, confirm the new folder appears under `testing-vaults/`.

**5. Inspect the diff.**

```
git diff testing-vaults/
```

Confirm that every difference is one you intended. Unexpected diffs are a signal something is wrong, not a reason to proceed.

**6. Run the reproducibility check locally.**

```
python scripts/generate_tester_vaults.py --out /tmp/regen
git diff --no-index testing-vaults /tmp/regen/testing-vaults
```

The diff must be empty. A non-empty diff means the generator is not deterministic for some input, which breaks the reproducibility guarantee.

**7. Run the answer-key assertion.**

```
python scripts/verify_manifests.py
```

This recomputes `noteCount`, `expectedTagCount`, `rawRegexTagCount`, and `linkCount` for each vault and confirms they match the values in `manifest.json`. Because the generator already regenerated the manifests in step 4, this step confirms the assertion script agrees with what was written.

**8. Open a PR.**

Describe the change you made to the generator and why. Include the diff output from step 5 so reviewers can see exactly what changed in vault content.

### CI gates for a testing vault change

Four of the CI gates bear on a testing vault change. All four must pass.

| Gate | What it checks |
|---|---|
| Answer-key assertion | Each vault's `manifest.json` matches a fresh recomputation over the vault content |
| Reproducibility | Regenerating from the committed seed produces the committed output byte-for-byte |
| Markdown lint | Docs and root markdown files pass `markdownlint-cli2` per `.markdownlint-cli2.jsonc` |
| Link resolution | Internal links in documentation resolve to real targets |

Note: the lint and link gates run on docs and root files only. Testing vault note bodies are excluded by design, because they deliberately contain malformed markdown that would fail lint by intent. The correctness guarantee for vault content comes from the answer-key and reproducibility gates, not from lint.

---

## Path 2 - Authored vault (methodology or role)

### What an authored vault is

Methodology and role vaults are hand-written PKM starters. Each vault demonstrates a specific organizational method or role-specific workflow through realistic, fictional worked examples that a reader can study and adapt.

Unlike testing vaults, authored vaults:

- are written by a contributor, not the generator,
- carry no `manifest.json` answer key (authored vaults are not answer-keyed), and
- must pass the full authored-vault CI gate set described below.

### Where it lives

Use kebab-case for the slug in all cases.

| Vault type | Root folder | Example |
|---|---|---|
| Methodology | `methodology-vaults/<slug>/` | `methodology-vaults/para/` |
| Role | `role-vaults/<slug>/` | `role-vaults/research-assistant/` |

### Steps

**1. Open an issue before you start.**

The methodology family shipped in v0.2.0 and the role family shipped in v0.3.0. Opening an issue first is still recommended to confirm scope and avoid duplicated effort before writing anything.

**2. Create the vault folder.**

Create `methodology-vaults/<slug>/` or `role-vaults/<slug>/` at the repository root.

**3. Follow the design standard.**

The elements below are the standard for a methodology vault. A role vault follows the same shape but replaces the canonical-source and independence-statement elements - a role is a person type, not a named method, so it cites no source and needs no independence statement - with a realistic role taxonomy, typed frontmatter for its key note type, and a saved Bases view. See the four role vault READMEs for the role pattern. Missing required elements fail review.

| Required element | Notes |
|---|---|
| `START-HERE.md` | Orientation note a reader opens first. Explains the method and the vault layout. |
| 2 to 4 worked example notes | Realistic, complete, fictional content. Not stub or placeholder files. |
| `Templates/` folder | At least one note template the reader can copy for their own notes. |
| Canonical source | Book, paper, or primary web resource that defines or popularized the method. Author, title, publisher, year, and ISBN or URL where available. Appears in the README context primer section. |
| Independence statement | Names the method's originator and disclaims affiliation with any trademark holder. See any existing methodology README for the pattern. |
| `README.md` | Per-vault README following the schema in step 4 below. |

**4. Write the `README.md`.**

The per-vault README follows a fixed schema. Every section is required.

| Section | Content |
|---|---|
| Vault title (h1) and one-line description | What the vault is and what method it demonstrates. |
| "What this vault is" | Scope statement: what is included and what is not. |
| "Scaffolding and folder overview" | One line per file or folder in the vault. |
| "How to use it" | Numbered steps from opening the vault in Obsidian to writing a first real note. |
| "Context primer" | Background on the method and the canonical source with full citation. |
| "Independence statement" | Names the method's originator and disclaims affiliation with any trademark holder. |
| "Version and changelog" | `vaultVersion` as SemVer, Obsidian version tested against, and a Keep a Changelog entry. |

See [`methodology-vaults/para/README.md`](../../methodology-vaults/para/README.md) and [`methodology-vaults/gtd/README.md`](../../methodology-vaults/gtd/README.md) for worked examples of this schema.

**5. Use fictional sample content only.**

Every name, email address, phone number, company name, and URL in worked example notes must be invented and clearly fictional. Use these reserved ranges:

- Email addresses: reserved documentation domains only - `@example.com`, `@example.org`, or `@example.net` (RFC 2606).
- Phone numbers: the North American 555-01xx range (`555-0100` through `555-0199`), reserved for fictional use.
- Company names, project names, and person names: invent them freely. Do not base them on real individuals or organizations.

Never commit real personal data. The privacy scan CI gate will reject any PR that contains non-fictional personal information.

**6. Do not include `manifest.json`.**

Authored vaults are not answer-keyed. Only testing vaults carry a `manifest.json`.

**7. Run local checks before opening a PR.**

Run markdown lint over the new vault folder:

```
npx markdownlint-cli2 "methodology-vaults/<slug>/**/*.md"
```

Walk every relative markdown link in your vault and confirm it resolves to a real file. Walk every wikilink and confirm the target note exists in the vault folder.

**8. Open a PR.**

Describe the vault, the method it implements, the fictional content theme you chose for the worked examples, and the canonical source you are citing.

### CI gates for an authored vault

| Gate | What it checks |
|---|---|
| Markdown lint | All files under `methodology-vaults/` and `role-vaults/` pass `markdownlint-cli2` per `.markdownlint-cli2.jsonc` |
| Link resolution (markdown) | Relative markdown links in the vault resolve to real file targets |
| Link resolution (wikilinks) | Wikilinks in the vault resolve to notes that exist in the vault folder |
| Typed-frontmatter schema validation | Required frontmatter fields are present and correctly typed where the schema specifies them |
| Privacy scan | No real personal data: no real emails (outside reserved domains), no real phone numbers (outside the 555-01xx range) |
| Opens-as-vault | The vault folder can be opened as a vault in Obsidian without errors |

All of these gates run in CI on every push and pull request. Run the equivalent checks locally before opening a PR so CI confirms rather than discovers.

---

## Golden rules

Both paths must follow these rules. Breaking any of them will get a PR rejected.

- **"Testing vaults", never "fixtures."** The word "fixture" must not appear anywhere in tracked files.
- **Generator is the source of truth for testing vaults.** Never hand-edit files under `testing-vaults/`. To change a testing vault, change the generator and regenerate.
- **No zip archives committed.** Distribution zips are built by CI and attached to GitHub Releases only. `*.zip` is gitignored; keep it that way.
- **No em dashes or en dashes.** Use " - ", a comma, or a restructured sentence. The rule is enforced by a PreToolUse hook in the development environment.
- **LF line endings only.** `.gitattributes` pins LF across platforms. Do not introduce CRLF.
- **Authored vault content is CC0.** See [`LICENSE-CONTENT`](../../LICENSE-CONTENT).

---

## See also

- [`AGENTS.md`](../../AGENTS.md) - golden rules, layout, and contribution flow (canonical reference for all agents and contributors).
- [`CONTRIBUTING.md`](../../CONTRIBUTING.md) - contributor workflow and PR process.
- [`docs/ci/ci-plan.md`](../ci/ci-plan.md) - the CI gates, how they work, and which scope each covers.
- [`scripts/generate_tester_vaults.py`](../../scripts/generate_tester_vaults.py) - the generator, source of truth for all testing vault content.
- [`docs/guides/using-a-testing-vault.md`](using-a-testing-vault.md) - how plugin developers use the testing vaults once they exist.
- [`docs/guides/choosing-a-methodology.md`](choosing-a-methodology.md) - overview of the four methodology vaults and when to use each.
- [`methodology-vaults/para/README.md`](../../methodology-vaults/para/README.md) - worked example of the per-vault README schema (PARA).
- [`methodology-vaults/gtd/README.md`](../../methodology-vaults/gtd/README.md) - worked example of the per-vault README schema (GTD).

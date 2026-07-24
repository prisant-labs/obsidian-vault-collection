# scripts/

Tooling for the vault collection. Every script carries a full module docstring at the top of the file (usage, flags, and exact semantics); this page is the map, and [`../docs/ci/ci-plan.md`](../docs/ci/ci-plan.md) describes the CI gates that run them.

CI pins Python to 3.12 to match the interpreter the committed testing vaults were generated with, since reproducibility depends on a stable random sequence.

| Script | What it does | CI gate |
|--------|--------------|---------|
| [`generate_tester_vaults.py`](generate_tester_vaults.py) | Deterministic generator for the testing vaults. The source of truth for `testing-vaults/` content: never hand-edit a generated note, change the generator and regenerate. | reproducibility |
| [`verify_manifests.py`](verify_manifests.py) | Answer-key assertion: recomputes each testing vault's counted fields (importing the generator's census) and asserts they match `manifest.json`. | answer-key |
| [`check_links.py`](check_links.py) | Resolves relative Markdown links (docs and authored vaults) and `[[wikilinks]]` (authored vaults) to real targets. | links |
| [`validate_frontmatter.py`](validate_frontmatter.py) | Typed-frontmatter schema validation for the authored vaults, against a per-vault schema registry keyed by vault path. | frontmatter |
| [`scan_privacy.py`](scan_privacy.py) | Fails on likely-real personal data in authored vault content (`.md`, `.base`, `.canvas`), allowing only reserved `example` domains and 555-01xx numbers. | privacy |

The re-runnable multi-agent documentation orchestration harness lives in [`orchestration/`](orchestration/README.md).

## Running the gates locally

```
python scripts/verify_manifests.py
python scripts/generate_tester_vaults.py --out /tmp/regen && git diff --no-index testing-vaults /tmp/regen
python scripts/check_links.py
python scripts/validate_frontmatter.py
python scripts/scan_privacy.py
npx --yes markdownlint-cli2
```

Licensing: everything under `scripts/` is MIT ([`../LICENSE-CODE`](../LICENSE-CODE)).

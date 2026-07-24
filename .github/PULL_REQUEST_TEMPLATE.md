## What changed and why

<!-- Describe the change and its motivation. Link any related issue with "Closes #N" or "Related to #N". -->



## Checklist

### Every PR

- [ ] The change is described above, including the motivation, not just what was done.
- [ ] No zip archives are committed (`*.zip` is gitignored; CI builds and attaches them to releases).
- [ ] The word "fixtures" does not appear anywhere in the diff (use "testing vaults" instead).

### If the generator changed (scripts/generate_tester_vaults.py)

- [ ] All four tiers were regenerated: `python scripts/generate_tester_vaults.py`
- [ ] The reproducibility diff is clean: only the intended differences appear, and regenerating from the committed seed reproduces the output byte-for-byte.
- [ ] Each affected vault's `manifest.json` answer key was also regenerated so CI's assertion can pass.

### Validation

- [ ] `python scripts/verify_manifests.py` passes locally (or is not yet applicable for this change).
- [ ] CI is green: answer-key assertion, reproducibility check, link resolution, and lint all pass. For authored vault changes, also confirm typed-frontmatter schema validation, privacy scan, and structure check pass.

### Review notes

<!-- Optional: flag anything you want a maintainer to look at closely, or explain any CI check that is expected to be skipped for this PR. -->

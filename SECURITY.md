# Security Policy

## Scope

This repository ships Markdown testing vaults plus Python and CI scripts. There is no runtime service, server, or deployed application, and nothing here executes automatically against your system beyond what you choose to run yourself: the generator (`scripts/generate_tester_vaults.py`), a validator script, or opening a testing vault in Obsidian. The realistic attack surface is the source you clone or download, not a hosted product.

## What to report here

- A malicious or tampered script anywhere in this repo, most likely `scripts/generate_tester_vaults.py` or a validator under `scripts/`.
- A supply-chain issue in CI, for example a GitHub Actions workflow pinned to an untrusted action, a compromised dependency, or a workflow granted more permission than it needs.
- Data that should not be public: real personal data, credentials, tokens, or secrets appearing in a testing vault, script, or doc. Sample content in the testing vaults is fictional by design; see `AGENTS.md` for the project's data rules, so any real personal data present is itself a security-relevant defect worth reporting here.

General bugs that are not security issues, such as a testing vault not matching its `manifest.json` answer key, a broken link, or a generator crash on valid input, should go through the normal flow in `CONTRIBUTING.md` instead.

## How to report privately

Do not open a public GitHub issue or pull request for a suspected vulnerability; that discloses it before there is a fix.

Use GitHub's private vulnerability reporting for this repository instead: open the repository's Security tab and select "Report a vulnerability," or go directly to `https://github.com/prisant-labs/obsidian-vault-collection/security/advisories/new`. This creates a private draft security advisory visible only to maintainers until they choose to publish it.

If for some reason that path is unavailable to you, open a regular issue that says only that you have a security report to make - with no vulnerability details - and a maintainer will follow up through a private channel.

## Supported versions

| Version | Supported |
|---|---|
| Latest release (currently v1.0.0) | Yes |
| Anything older | No |

This project supports only the latest tagged release. As new versions ship, only the newest one is supported; there is no separate security-maintenance branch for older releases.

## No bounty

This project does not run a bug bounty program and does not offer monetary rewards for reports. We will credit reporters, at their preference, once an issue is disclosed and fixed.

---
type: project
status: active
started: "2026-05-01"
supervisor: "Prof. A. Hartmann"
---

# Cross-Lingual Alignment Study

## Goal

Determine whether explicit typological supervision (as in Vasquez et al. 2023) improves sentence-level cross-lingual alignment beyond what emerges implicitly in multilingual pre-training (as characterized by Okonkwo and Ruiz 2024), and whether the benefit scales to zero-shot transfer on downstream NLP tasks.

## Research questions

1. Does injecting typological priors produce higher alignment scores than a vanilla mBERT baseline on held-out language pairs?
2. Is the alignment gain task-agnostic, or does it depend on the evaluation task (NER vs. dependency parsing vs. sentence retrieval)?
3. Which typological feature categories (word order, morphological type, case marking) contribute most to the gain?

## Hypothesis

Explicit typological supervision will improve alignment for typologically distant language pairs by at least 3 F1 points on zero-shot NER, but gains will be smaller and noisier on sentence retrieval, where implicit alignment already approaches the ceiling.

## Status and open questions

- [x] Literature review complete (see `Literature/`)
- [x] EXP-001: mBERT alignment baseline (see [[EXP-001 - Alignment probe baseline on multilingual BERT]])
- [ ] EXP-002: Typological-prior model alignment probe
- [ ] EXP-003: Zero-shot NER comparison (mBERT vs. prior model)
- [ ] EXP-004: Zero-shot dependency parsing comparison

Open question: Which 10 target languages to use for the typological-distance analysis? Current candidates: Finnish, Turkish, Swahili, Hindi, Mandarin, Wolof, Quechua, Japanese, Arabic, and Georgian.

## Key literature

- [[Okonkwo and Ruiz 2024 - Latent structure in multilingual embeddings]] - main baseline and alignment metric
- [[Vasquez et al 2023 - Typological features as priors for cross-lingual transfer]] - typological prior method to compare against

## Collaborators and contacts

- Supervisor: Prof. A. Hartmann (a.hartmann@linguistics.example.edu)
- Lab contact for compute allocation: gpu-access@hpc.example.net

## Target output

- Conference paper submission (target: EMNLP 2027)
- Thesis chapter 3

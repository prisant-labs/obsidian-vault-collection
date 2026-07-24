---
type: literature
authors: "Okonkwo, M.; Ruiz, D."
year: 2024
status: reading
---

# Latent Structure in Multilingual Embeddings: A Cross-Lingual Alignment Study

## Summary

Okonkwo and Ruiz show that multilingual sentence encoders trained on parallel corpora develop language-agnostic subspaces that cluster semantically equivalent sentences across 18 typologically diverse languages, even for language pairs absent from the training set. The effect is strongest for languages with shared morphological families and weakest for isolating languages.

## Key findings

- Semantic alignment across languages emerges without explicit cross-lingual supervision in 14 of 18 tested language pairs.
- Isolating languages (Vietnamese, Mandarin in this corpus) show roughly 30 percent weaker alignment scores than inflected-language pairs.
- A probing classifier trained on aligned subspace dimensions recovers sentence meaning with 87 percent accuracy on held-out pairs.

## Methods

Sentence encoders pre-trained on a 50M-sentence parallel corpus. Alignment evaluated with a cosine-similarity probe on 5,000 sentence pairs per language pair. Typological diversity drawn from WALS features for sampling.

## Relevance to my work

This is directly upstream of Chapter 3. The alignment metric they use (cosine similarity in the aligned subspace) is the baseline I need to beat. I also want to look at their supplementary data on Mandarin pairs more carefully.

## Open questions

- Does alignment hold at document level, or only sentence level?
- What happens when the parallel corpus has very little coverage for a target language?

## Notes

Supplementary data available at data.example-nlp.org/multilingual-alignment (accessed 2026-07-23). Contact: m.okonkwo@linguistics.example.edu.

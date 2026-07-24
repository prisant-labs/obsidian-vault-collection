---
type: experiment
date: "2026-07-15"
status: complete
project: "Cross-Lingual Alignment Study"
---

# EXP-001: Alignment Probe Baseline on Multilingual BERT

## Hypothesis

A linear probe trained on mBERT's [CLS] representations, using the cosine-similarity alignment metric from [[Okonkwo and Ruiz 2024 - Latent structure in multilingual embeddings]], will reproduce their reported 87 percent accuracy on held-out English-Spanish sentence pairs.

## Setup and parameters

- Model: `bert-base-multilingual-cased` (via HuggingFace Transformers 4.38)
- Probe: single linear layer, 768 input, 2 output (aligned / not-aligned)
- Dataset: 5,000 English-Spanish sentence pairs from Tatoeba (filtered to exclude pairs with proper nouns)
- Train/eval split: 4,000 / 1,000
- Learning rate: 2e-4, Adam, 10 epochs
- Hardware: lab workstation gpu-03.example-lab.net, RTX 3090, 24 GB VRAM

## Procedure

1. Loaded mBERT from HuggingFace and extracted [CLS] embeddings for each sentence in each pair.
2. Computed cosine similarity between English and Spanish [CLS] vectors per pair.
3. Trained the linear probe on the 4,000 training pairs with binary labels (positive: parallel; negative: shuffled-pair).
4. Evaluated on the 1,000 held-out pairs.

## Results

- Probe accuracy on held-out set: 84.2%
- F1 (aligned class): 0.83
- Average cosine similarity for positive pairs: 0.71
- Average cosine similarity for negative pairs: 0.29

## Interpretation

We fall 2.8 points short of Okonkwo and Ruiz's reported 87 percent. The gap is likely a dataset difference: they used their proprietary 50M-sentence corpus for evaluation; we used Tatoeba, which has shorter, simpler sentences. The directional result holds and the baseline is usable.

## Next steps

- EXP-002: Repeat with the Vasquez et al. typological-prior model to compare alignment scores.
- Check whether sentence length distribution in Tatoeba explains the gap (bucket analysis).

## Notes

Run script: `scripts/exp001_alignment_probe.py`. Outputs saved to `results/exp001/` on the lab NAS. Job log available at jobs.example-lab.net/exp-001 (requires lab VPN).

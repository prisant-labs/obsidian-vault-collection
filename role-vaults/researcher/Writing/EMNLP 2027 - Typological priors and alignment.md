---
type: writing
status: outline
target: "EMNLP 2027"
---

# EMNLP 2027: Typological Priors and Cross-Lingual Alignment

## Abstract (draft)

We investigate whether explicit typological supervision improves sentence-level cross-lingual alignment beyond implicit alignment in multilingual pre-training. Using the alignment probe from Okonkwo and Ruiz (2024) as a baseline, we compare vanilla mBERT against a typological-prior model following Vasquez et al. (2023) across 10 typologically diverse language pairs. We find that typological priors improve alignment for distant pairs by X F1 points on NER and Y points on sentence retrieval. Gains are largest for morphologically rich languages distant from English and smallest for analytic languages where implicit alignment already saturates.

(Fill in X and Y once EXP-003 and EXP-004 are complete.)

## Outline

### 1. Introduction

- The cross-lingual transfer problem
- Implicit vs. explicit typological signal
- Our research questions and contributions

### 2. Background

- Multilingual pre-training and emergent alignment (Okonkwo and Ruiz 2024)
- Typological features as priors (Vasquez et al. 2023)
- Evaluation benchmarks: CoNLL-2003, WikiANN, MasakhaNER

### 3. Methods

- Alignment probe setup (from EXP-001)
- Typological-prior model setup (from EXP-002)
- Evaluation protocol for NER and dependency parsing

### 4. Results

- Alignment probe comparison (EXP-001 vs. EXP-002)
- Zero-shot NER results (EXP-003)
- Zero-shot dependency parsing results (EXP-004)
- Ablation: which typological feature categories matter most?

### 5. Discussion

- When does explicit supervision help vs. hurt?
- Limitations: dataset size, language sample coverage
- Implications for low-resource NLP

### 6. Conclusion

## Notes

Move finished paragraphs here as they are written. Keep the outline updated as section scopes shift.

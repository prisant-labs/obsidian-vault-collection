---
type: literature
authors: "Vasquez, C.; Ihejirika, N.; Sandstrom, P."
year: 2023
status: to-read
---

# Typological Features as Priors for Cross-Lingual Transfer Learning

## Summary

Vasquez, Ihejirika, and Sandstrom propose injecting WALS typological features as learned soft priors into a transformer fine-tuning stage, improving zero-shot transfer to low-resource languages by 4 to 9 F1 points on NER benchmarks.

## Key findings

- Typological priors improve zero-shot NER transfer for 8 of 10 target languages tested.
- Gains are largest for target languages that are typologically distant from English.
- The method adds negligible compute overhead at fine-tuning time.

## Methods

BERT-base fine-tuned with typological feature embeddings concatenated to the token representation. Evaluated on CoNLL-2003, WikiANN, and MasakhaNER.

## Relevance to my work

This could be the "prior injection" baseline for my experiment comparing explicit typological supervision against implicit alignment. Need to reproduce their NER results before using them as a comparison point.

## Open questions

- Does the method transfer to tasks other than NER (e.g., dependency parsing)?
- How sensitive are the gains to the quality of the WALS feature annotations?

## Notes

Not yet read in full. Queued after finishing the Okonkwo and Ruiz paper. Author contact: c.vasquez@compiling.example.org.

# Literature Survey: Explain-Back AI & Automated Student Assessment

Date: 2026-12-01

## 1. Introduction & Scope
This literature survey reviews the current state of research in Automated Student Answer Grading (ASAG), Natural Language Inference (NLI), generative learning by teaching, calibration and metacognition, prerequisite knowledge graphs, and spaced repetition memory scheduling.

## 2. Automated Student Answer Grading (ASAG)
ASAG evaluates student free-text responses against expert or reference answers. 
* **Traditional Approaches:** Cosine similarity over TF-IDF vectors, Latent Semantic Analysis (LSA), and edit distance metrics. While fast, they struggle with semantic paraphrasing and structural entailment.
* **Modern Transformer Approaches:** Fine-tuned BERT and RoBERTa models pretrained on educational corpora (e.g., SciEntsBank, Beetle from [SemEval-2013 Task 7](https://www.aclweb.org/anthology/S13-2070/)). These models achieve higher correlation with human annotators but can still suffer from hallucination and lack rigorous evidence attribution.

## 3. Natural Language Inference (NLI) & Evidence Validation
NLI categorizes sentence pairs into *entailment*, *contradiction*, or *neutral*. In educational assessment:
* Entailment indicates mastery of targeted concepts.
* Contradiction indicates active misconceptions.
* Neutral/Not demonstrated indicates insufficient coverage.
* *Key Requirement:* Strict evidence-anchored validation ensuring classifications map to literal transcript spans rather than black-box model inferences.

## 4. Learning by Teaching & Explain-Back Pedagogies
The "Protege effect" and generative learning theories demonstrate that when students must explain a concept in their own words, they engage in deeper metacognitive processing, identify knowledge gaps, and solidify conceptual schemas. ExplainBack AI structures this process into turn-based audio/text dialogue without requiring live full-duplex streaming complexity.

## 5. Calibration & Epistemic Confidence
Student and system calibration measures whether expressed confidence matches empirical accuracy. Expected Calibration Error (ECE) and Brier scores quantify calibration quality, ensuring the system only asserts confidence when backed by verifiable evidence.

## 6. Prerequisite Graphs & Spaced Repetition
* **Prerequisite Graphs:** Directed acyclic graphs (DAGs) modeling concept dependency structures.
* **Spaced Repetition:** Interval optimization algorithms (e.g., FSRS/SuperMemo derivatives) adapting review schedules based on mastery persistence and forgetting curves.

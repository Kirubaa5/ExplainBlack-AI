# Research Gap Analysis

Date: 2026-12-01

## 1. Identified Gaps in Current Literature

### A. Black-Box LLM Grading without Evidence Attribution
Most existing LLM-based educational assessment tools output scores or binary correct/incorrect grades without linking the assessment to exact transcript spans or evidence sentences, making audits impossible and undermining student trust.

### B. Over-reliance on Proprietary/Unvalidated Rubrics
Existing systems often conflate missing information with active misconceptions (labeling silence or incomplete answers as wrong), leading to discouraging feedback. ExplainBack AI enforces four distinct labels (*demonstrated*, *contradicted*, *not_demonstrated*, *uncertain*), where missing is never misclassified as a misconception.

### C. Lack of Unified Prerequisite-Aware Spaced Repetition in Explain-Back Loops
While spaced repetition and conversational tutoring exist as separate silos, integrating concept prerequisite dependency graphs directly with explain-back mastery updates and memory scheduling remains underexplored.

### D. Uncalibrated Model Confidence
Many systems present LLM outputs with unverified certainty. There is a lack of principled calibration frameworks ensuring that feedback confidence derives strictly from verified multi-annotator or evidence-validated hybrid pipelines.

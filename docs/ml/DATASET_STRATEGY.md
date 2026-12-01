# Dataset Strategy

Date: 2026-12-01

## 1. Data Governance & Content Version Control
* **Academic Content:** Stored in version-controlled JSON/YAML files accompanied by strict schema checks and developer import scripts.
* **Student Transcripts & Artifacts:** Stored securely with UTC timestamps. Private transcripts and recordings are never committed or exposed.

## 2. Leakage-Safe Splits
* **Learner/Topic Splits:** Experimental datasets enforce strict separation between training/validation/test splits across student cohorts and curriculum topics, preventing memorization and data leakage.
* **Dual Annotator Adjudication:** Ground truth labels for benchmark datasets require dual human annotator agreement with documented adjudication protocols.

# Proposed Methodology: ExplainBack AI

Date: 2026-12-01

## 1. Overview
ExplainBack AI implements a modular, evidence-validated pipeline for student conceptual assessment through turn-based explain-back interactions.

## 2. Core Architecture & Pipeline
1. **Turn-Based Input Ingestion:** Audio (via reliable PTT) or text transcript captured and chunked per conversational turn.
2. **Concept Extraction & Mapping:** Identifying targeted concepts against version-controlled academic content (JSON/YAML).
3. **Classification & Four-Label Taxonomy:**
   * `demonstrated`: Concept correctly explained with literal transcript evidence.
   * `contradicted`: Concept actively misstated with literal transcript evidence of misconception.
   * `not_demonstrated`: Concept absent or omitted (never conflated with misconception).
   * `uncertain`: Ambiguous or unparseable student explanation.
4. **Deterministic Scoring Engine:**
   * Coverage = `(correct_weight / required_weight) * 100`
   * Accuracy = `(correct_score / (correct_score + wrong_score)) * 100`
   * Zero denominator yields `null`. Unassessed dimensions remain `null`.
5. **Feedback & Spaced Repetition Scheduling:** Updating mastery states, prerequisite graph traversal, and scheduling subsequent review intervals.

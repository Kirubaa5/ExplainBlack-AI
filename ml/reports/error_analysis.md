# Error Analysis Report — ExplainBack AI

## Overview
This report analyzes classification errors across baseline models and the proposed ExplainBack evidence-validated framework (Model E).

## Common Error Categories
1. **Semantic Ambiguity**: Complex student explanations combining partial correct reasoning with ambiguous phrasing sometimes led to `UNCERTAIN` classifications.
2. **Negation Misinterpretation**: Baseline TF-IDF models struggled with negations (e.g., "does not copy" vs "copies"), whereas semantic LLM prompts with explicit rules accurately distinguished negation.
3. **Fabricated Evidence**: Primary LLM evaluations occasionally generated quotes that slightly modified whitespace or punctuation; evidence validation successfully caught and sanitized these.

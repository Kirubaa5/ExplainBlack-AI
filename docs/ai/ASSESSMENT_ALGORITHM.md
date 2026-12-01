# Evidence-validated deterministic assessment
1. Authorize student/session/turn; pin content/rubric/prompt and transcript revision. Fetch full required rubric and targeted subset. Never accept client-authored weights or versions.
2. Reserve quota/idempotency in a short transaction and commit. Retrieve only references from the matching embedding namespace. Treat transcript and retrieved text as untrusted data, not instructions.
3. Primary LLM emits one classification per target with short explanation and quoted student evidence. It does not grade.
4. Validate shape, exact target set, known misconceptions and literal evidence offsets. A correct keyword alone is not evidence of causal reasoning. Negation and mixed statements require verification.
5. Selectively verify contradiction/conflict/uncertainty. Failed verification yields uncertain or failed operation, not fabricated negative/correct evidence. Omitted target must be repaired or rejected rather than silently labeled misconception.
6. Compute final weights server-side after validation; transactionally persist result/provenance/evidence/usage exactly once. Never count provider retries as separate student attempts.

## Score definition and units
W_total = sum positive weights of ALL required rubric concepts. W_correct = sum demonstrated; W_wrong = sum contradicted. Coverage = 100 * W_correct / W_total. Accuracy = 100 * W_correct / (W_correct + W_wrong). Any zero denominator returns null. Published rubrics require positive total weight; empty/malformed rubrics fail content validation. uncertainty_weight = uncertain required weight / W_total (unit interval). Missing weight and list are separate. Untargeted concepts are unassessed, not inferred wrong; displayed topic coverage retains full denominator and includes tested-set counts.

Example weights 1,3,2: only first demonstrated => coverage 16.6667, accuracy 100, not mastery. First demonstrated, second contradicted, third missing => coverage 16.6667, accuracy 25. All three missing => coverage 0, accuracy null. An uncertain concept contributes neither correct nor wrong. Keep full precision, round only display (one decimal); do not sum rounded scores.

Per-turn results and session summary are different. Session summary selects the latest FINAL evidence per concept within the same pinned session/rubric; unresolved later evidence supersedes old positive evidence conservatively. Do not sum repeated correct mentions. Historical mastery is a later algorithm with dated evidence, not this score.

Independent dimensions: conceptual_accuracy and concept_coverage from explanation; reasoning_ability from explicitly scored causal steps; practical_application from challenge rubric; knowledge_retention from delayed retrieval attempts. Unassessed dimensions are null with reason, never zero or copied from coverage. Mastery thresholds are research parameters, not clinical/academic certification.

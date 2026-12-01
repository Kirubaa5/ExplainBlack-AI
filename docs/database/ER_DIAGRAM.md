# Phase 0 — Entity relationship diagram

This is actual Mermaid `erDiagram` source for **all 26 explicitly requested entity names**. The request calls them 27, but its enumerated list contains 26; no speculative table is added. Every entity has a UUID primary key, including associative entities. The complete column types/nullability/defaults and exact composite FK tuples are in `DATA_DICTIONARY.md`; transaction semantics and the migration-only plan are in `DATABASE_DESIGN.md`.

## How to read

- `||` means exactly one, `o|` means zero or one, `o{` means zero or many. A line joins a parent to its children; nullable links allow zero parents. All relationships are non-identifying (`..`) because children have independent UUID PKs.
- `PK`, `FK`, and `UK` annotate representative attributes. Repeated owner/version columns participate in **composite** FKs; their presence does not imply that independent single-column FKs alone suffice.
- `topic_id` and `concept_id` are stable **string public keys**. `topic_uuid` and `concept_uuid` are internal UUID links. `content_version_id` pins both immutable content and its rubric. `evaluation_prompt_version_id` is the session's primary prompt; a request's `prompt_version_id` is the actual immutable evaluation/verification prompt used.
- `assessment_turns` is the assessment aggregate. `student_responses` is its immutable evidence. There is no omitted `assessments` entity.
- Layout deliberately uses Mermaid's default monochrome/theme styling, no custom colors, no color-only encodings, and no render-specific configuration. Entity names and relationship labels carry meaning; the dictionary is the accessible table alternative. This is a static schema document, not an interactive analytics plot.
- **Validation limitation:** no Mermaid renderer (`mmdc`) was available in the environment at creation. Entity/relationship coverage can be checked as text, but rendered layout, crossings, and label collisions have not been visually verified. Render in a Mermaid-capable Markdown viewer and use zoom/full-width mode; no screenshot/render success is claimed.

## Complete relational overview

```mermaid
erDiagram
    users {
        uuid id PK
        text email UK
        text password_hash
        timestamptz disabled_at
    }
    refresh_tokens {
        uuid id PK
        uuid user_id FK
        uuid family_id
        uuid parent_token_id FK,UK
        text token_hash UK
        timestamptz expires_at
    }
    student_profiles {
        uuid id PK
        uuid user_id FK,UK
        text timezone
        numeric daily_ai_budget_usd
    }
    subjects {
        uuid id PK
        text subject_key UK
        text title
    }
    topics {
        uuid id PK
        uuid subject_id FK
        text topic_id UK
        text title
    }
    concepts {
        uuid id PK
        uuid subject_id FK
        text concept_id UK
        text title
    }
    topic_concepts {
        uuid id PK
        uuid topic_uuid FK
        uuid content_version_id FK
        uuid subject_id FK
        uuid concept_uuid FK
        numeric rubric_weight
    }
    concept_prerequisites {
        uuid id PK
        uuid topic_uuid FK
        uuid content_version_id FK
        uuid concept_uuid FK
        uuid prerequisite_concept_uuid FK
    }
    reference_explanations {
        uuid id PK
        uuid topic_uuid FK
        uuid content_version_id FK
        uuid concept_uuid FK
        text reference_key
    }
    misconceptions {
        uuid id PK
        uuid topic_uuid FK
        uuid content_version_id FK
        uuid concept_uuid FK
        text misconception_key
    }
    question_bank {
        uuid id PK
        uuid topic_uuid FK
        uuid content_version_id FK
        uuid concept_uuid FK
        text question_key
    }
    practical_challenges {
        uuid id PK
        uuid topic_uuid FK
        uuid content_version_id FK
        uuid concept_uuid FK
        text challenge_key
    }
    content_versions {
        uuid id PK
        uuid topic_uuid FK
        uuid subject_id FK
        integer revision
        text rubric_version_key UK
        text bundle_sha256
    }
    assessment_sessions {
        uuid id PK
        uuid student_id FK
        uuid topic_uuid FK
        uuid content_version_id FK
        uuid evaluation_prompt_version_id FK
        text status
    }
    assessment_turns {
        uuid id PK
        uuid student_id FK
        uuid session_id FK
        uuid topic_uuid FK
        uuid content_version_id FK
        uuid evaluation_prompt_version_id FK
        uuid question_id FK
        uuid challenge_id FK
        uuid accepted_ai_request_id FK,UK
        numeric coverage_score
        numeric accuracy_score
        numeric uncertainty_weight
    }
    student_responses {
        uuid id PK
        uuid student_id FK
        uuid session_id FK
        uuid turn_id FK,UK
        uuid topic_uuid FK
        uuid content_version_id FK
        text response_text
    }
    concept_evaluations {
        uuid id PK
        uuid student_id FK
        uuid turn_id FK
        uuid response_id FK
        uuid topic_uuid FK
        uuid content_version_id FK
        uuid concept_uuid FK
        text label
    }
    confidence_records {
        uuid id PK
        uuid student_id FK
        uuid turn_id FK
        uuid topic_uuid FK
        uuid content_version_id FK
        uuid concept_uuid FK
        smallint confidence_rating
    }
    student_concept_mastery {
        uuid id PK
        uuid student_id FK
        uuid topic_uuid FK
        uuid content_version_id FK
        uuid concept_uuid FK
        numeric mastery_score
        text state
    }
    mastery_evidence {
        uuid id PK
        uuid student_id FK
        uuid mastery_id FK
        uuid concept_evaluation_id FK,UK
        uuid concept_uuid FK
        uuid content_version_id FK
        numeric effective_weight
        numeric earned_weight
    }
    challenge_submissions {
        uuid id PK
        uuid student_id FK
        uuid turn_id FK,UK
        uuid response_id FK,UK
        uuid challenge_id FK
        uuid topic_uuid FK
        uuid content_version_id FK
        jsonb submission_payload
    }
    review_schedules {
        uuid id PK
        uuid student_id FK
        uuid mastery_id FK,UK
        uuid concept_uuid FK
        uuid content_version_id FK
        timestamptz due_at
    }
    review_attempts {
        uuid id PK
        uuid student_id FK
        uuid schedule_id FK
        uuid concept_evaluation_id FK,UK
        uuid concept_uuid FK
        uuid content_version_id FK
        timestamptz attempted_at
    }
    prompt_versions {
        uuid id PK
        text prompt_key
        integer version
        text purpose
        text template_sha256
    }
    ai_request_records {
        uuid id PK
        uuid student_id FK
        uuid session_id FK
        uuid turn_id FK
        uuid response_id FK
        uuid content_version_id FK
        uuid evaluation_prompt_version_id FK
        uuid prompt_version_id FK
        uuid parent_request_id FK
        text state
        numeric reserved_usd
        date quota_date
    }
    ai_usage_logs {
        uuid id PK
        uuid request_id FK,UK
        uuid student_id FK
        date quota_date FK
        numeric cost_usd
    }

    users ||..o{ refresh_tokens : owns
    refresh_tokens o|..o| refresh_tokens : rotates_to
    users ||..o| student_profiles : has_profile
    subjects ||..o{ topics : contains
    subjects ||..o{ concepts : defines
    topics ||..o{ content_versions : publishes
    content_versions ||..o{ topic_concepts : freezes_rubric
    concepts ||..o{ topic_concepts : appears_in
    topic_concepts ||..o{ concept_prerequisites : dependent_member
    topic_concepts ||..o{ concept_prerequisites : prerequisite_member
    topic_concepts ||..o{ reference_explanations : has_reference
    topic_concepts ||..o{ misconceptions : has_contradiction_catalog
    topic_concepts ||..o{ question_bank : focal_member
    topic_concepts ||..o{ practical_challenges : focal_member
    student_profiles ||..o{ assessment_sessions : owns_sessions
    content_versions ||..o{ assessment_sessions : pins_bundle_and_rubric
    prompt_versions ||..o{ assessment_sessions : pins_primary_prompt
    assessment_sessions ||..o{ assessment_turns : contains_turns
    question_bank o|..o{ assessment_turns : question_branch
    practical_challenges o|..o{ assessment_turns : challenge_branch
    assessment_turns ||..o| student_responses : receives_evidence
    student_responses ||..o{ concept_evaluations : supports_classification
    topic_concepts ||..o{ concept_evaluations : supplies_criterion
    assessment_turns ||..o{ confidence_records : captures_self_report
    topic_concepts ||..o{ confidence_records : scopes_self_report
    student_profiles ||..o{ student_concept_mastery : owns_mastery
    topic_concepts ||..o{ student_concept_mastery : scopes_mastery
    student_concept_mastery ||..o{ mastery_evidence : accumulates
    concept_evaluations ||..o| mastery_evidence : contributes_once
    student_responses ||..o| challenge_submissions : has_practical_payload
    assessment_turns ||..o| challenge_submissions : pins_exact_challenge
    student_concept_mastery ||..o| review_schedules : schedules
    review_schedules ||..o{ review_attempts : records_reviews
    concept_evaluations ||..o| review_attempts : completes_once
    student_responses ||..o{ ai_request_records : evaluated_by_attempts
    prompt_versions ||..o{ ai_request_records : uses_actual_prompt
    ai_request_records o|..o{ ai_request_records : derives_attempt
    ai_request_records o|..o| assessment_turns : accepted_result
    ai_request_records ||..o| ai_usage_logs : settles_once
```

## Relationship qualifications not expressible by simple crow's feet

| Relationship / scope | Required stronger invariant |
|---|---|
| User to profile | At most one profile/account; profile required before personal learning work. User may exist briefly before onboarding completes. |
| Topic version to rubric members | At least one member at **publication commit**. Diagram's zero-many describes creation-time FK cardinality; sealed empty bundles are forbidden. |
| Rubric member to references | At least one reference at publication commit. |
| Question/challenge to turn | Exactly one branch non-null, never both; selected item's version/topic and focal concept must match turn pins/target set. |
| Turn to response | Zero before submission, exactly one for ready/evaluating/evaluated turns. Challenge turns additionally require one challenge submission. |
| Response to accepted concept evaluations | Exactly one evaluation per frozen target when the turn is evaluated; none for untargeted concepts. A failed request alone produces no accepted evaluations. |
| Content membership across assessment | Session, turn, response, concept evaluation, confidence and challenge payload use complete student/session/turn/topic/version/prompt composite FK chains. Lines aggregate these multi-column constraints. |
| Accepted AI request to turn | Each request can win at most one turn, and each evaluated turn has exactly one accepted successful request for its sole response. The two directions of dependence are intentional; accepted FK is added after request table creation. |
| Parent request to child attempt | Parent is optional, earlier, acyclic and for the identical response; verification requires a parent and its own immutable verification prompt. |
| Request to usage log | Zero while unresolved; exactly one for terminal state. Charged failures still have logs. Unknown outcomes retain reservations and have no final settlement. |
| Evaluation to mastery evidence | At most one via UNIQUE, and exactly one for a finalized accepted evaluation under deferred finalization checks. Student/concept/topic/rubric identity matches both ends. |
| Mastery to review schedule | At most one via UNIQUE; initial evidence creates it in the same transaction. |
| Review attempts | Same student/concept/topic/rubric in schedule and evaluation; source mastery evidence must exist. No client-authored correctness. |
| Refresh rotation | Optional parent and at most one child, same user/family, acyclic; family root unique. |

## Validated non-FK set references

These references are explicitly checked by triggers, not ordinary scalar FKs. They are listed separately rather than drawing misleading ordinary FK edges.

| Source | Target | Rule |
|---|---|---|
| assessment_turns.target_concept_uuids | topic_concepts | Nonempty distinct set from exact topic/rubric; immutable before response |
| assessment_turns.recommended_followup_concept_uuids | topic_concepts | Distinct members of the same bundle; nullable before evaluation, empty permitted after |
| concept_evaluations.misconception_uuids | misconceptions | Same concept/topic/version; nonempty only for contradicted label |
| ai_request_records.validated_output | Frozen turn targets and misconception catalog | Public keys resolved/validated against immutable context before accepted relational writes |

Ownership is inherited through the drawn constrained parent chains; omitted transitive edges (for example usage log -> user through request/profile) do not represent missing ownership enforcement. The dictionary's exact FK inventory, immutable-publication checks, and transaction constraints take precedence over this abbreviated visual view.

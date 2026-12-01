# Phase 0 — Data dictionary

This is a normative PostgreSQL schema specification, not implemented DDL. It covers **all 26 explicitly named entities**; the request's count of 27 is inconsistent with its list. See `DATABASE_DESIGN.md` for publication, scoring, transactions, ownership, retention, and the staged Alembic plan. No admin or separate assessments table is specified.

## Reading rules and universal definitions

- Every column is specified either in its table below or in an explicitly included column group. Groups are literal column expansions, **not extra tables**. There are no implicit ORM columns beyond these expansions.
- `N` = NOT NULL; `Y` = nullable. `—` = no database default (required on insert if N); `NULL` = default NULL. All enum-like values are `text` with named CHECK constraints, not PostgreSQL enum types.
- **Every table includes B**: `id uuid N DEFAULT gen_random_uuid()` (PK); `created_at timestamptz N DEFAULT now()`. No composite primary keys. `created_at` is immutable. All timestamps are UTC instants; connection timezone is UTC.
- Text marked **nonblank** has `CHECK(length(btrim(value)) > 0)`. Public content keys are dot-separated (for example `python.binding`) and match `^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)*$`, with length <=128. SHA-256 strings are `text` with `CHECK(value ~ '^[0-9a-f]{64}$')`. Optional checked text is checked whenever non-null.
- All decimal columns reject PostgreSQL numeric `NaN`, `Infinity`, and `-Infinity`, in addition to specified bounds. Integer counters are nonnegative unless stated otherwise. No JSON number can bypass these guards.
- JSONB columns must have the stated top-level type and pass the named immutable schema validator. This is a future database validation function/trigger, not a claim PostgreSQL natively enforces JSON Schema. JSON arrays of identifiers prohibit nulls and duplicates. UUID arrays are one-dimensional with no nulls/duplicates; array-element referential checks use triggers that lock/restrict referenced records.
- All PK/UNIQUE constraints create B-tree indexes. Every FK tuple additionally needs a B-tree referencing index unless an existing index has **that same leading column sequence**. This universal rule is part of each table's index specification; it includes self and composite FKs. Additional query indexes are listed per table. Do not create exact duplicates.
- All FK updates are RESTRICT. All FK deletions are RESTRICT **except** the explicitly documented refresh-token-to-user CASCADE. Hard deletion of immutable rows is prohibited except through the controlled account erasure procedure for personal records. Published catalog/prompt rows cannot be erased by it.
- Every listed `UQ(...)` is a full unique constraint suitable as an FK target, even when its leading `id` makes it logically redundant. `IX(...)` is an ordinary B-tree index. `PIX(...) WHERE ...` is a partial index. Unique constraints with nullable columns follow PostgreSQL's ordinary null-distinct semantics unless specifically stated.
- Tables marked append-only prohibit ordinary UPDATE/DELETE. Mutable tables reject context/identity changes once inserted; `updated_at` (when present) is maintained by a database trigger on actual changes, not automatically by a column default.

### Literal context-column groups

| Group | Column | Type | Null | Default | Meaning |
|---|---|---|---|---|---|
| V | topic_uuid | uuid | N | — | Internal topic identity |
| V | content_version_id | uuid | N | — | Exact sealed content **and rubric** version UUID |
| S | student_id | uuid | N | — | student_profiles.id; never users.id |
| S | session_id | uuid | N | — | assessment_sessions.id |
| S | topic_uuid | uuid | N | — | Inherited session topic |
| S | content_version_id | uuid | N | — | Inherited session content/rubric pin |
| S | evaluation_prompt_version_id | uuid | N | — | Inherited session primary evaluation prompt pin |
| T | student_id | uuid | N | — | Same as S |
| T | session_id | uuid | N | — | Same as S |
| T | topic_uuid | uuid | N | — | Same as S |
| T | content_version_id | uuid | N | — | Same as S |
| T | evaluation_prompt_version_id | uuid | N | — | Same as S |
| T | turn_id | uuid | N | — | assessment_turns.id |
| R | student_id | uuid | N | — | Same as T |
| R | session_id | uuid | N | — | Same as T |
| R | topic_uuid | uuid | N | — | Same as T |
| R | content_version_id | uuid | N | — | Same as T |
| R | evaluation_prompt_version_id | uuid | N | — | Same as T |
| R | turn_id | uuid | N | — | Same as T |
| R | response_id | uuid | N | — | student_responses.id |
| M | student_id | uuid | N | — | Mastery owner |
| M | topic_uuid | uuid | N | — | Mastery topic |
| M | content_version_id | uuid | N | — | Mastery rubric/version |
| M | concept_uuid | uuid | N | — | Mastery concept |

Group notation in constraint lists expands in the displayed order. For example, `FK(S) -> assessment_sessions(id-context)` means **exactly** `(student_id, session_id, topic_uuid, content_version_id, evaluation_prompt_version_id) -> assessment_sessions(student_id, id, topic_uuid, content_version_id, evaluation_prompt_version_id)`. The following abbreviations remove ambiguity:

| FK name | Exact child tuple -> exact parent tuple |
|---|---|
| FK-V | `(topic_uuid,content_version_id) -> content_versions(topic_uuid,id)` |
| FK-S | `(student_id,session_id,topic_uuid,content_version_id,evaluation_prompt_version_id) -> assessment_sessions(student_id,id,topic_uuid,content_version_id,evaluation_prompt_version_id)` |
| FK-T | `(student_id,session_id,topic_uuid,content_version_id,evaluation_prompt_version_id,turn_id) -> assessment_turns(student_id,session_id,topic_uuid,content_version_id,evaluation_prompt_version_id,id)` |
| FK-R | `(student_id,session_id,topic_uuid,content_version_id,evaluation_prompt_version_id,turn_id,response_id) -> student_responses(student_id,session_id,topic_uuid,content_version_id,evaluation_prompt_version_id,turn_id,id)` |
| FK-member | `(topic_uuid,content_version_id,concept_uuid) -> topic_concepts(topic_uuid,content_version_id,concept_uuid)` |
| FK-M | `(mastery_id,student_id,topic_uuid,content_version_id,concept_uuid) -> student_concept_mastery(id,student_id,topic_uuid,content_version_id,concept_uuid)` |

These composite FKs enforce every component even if a malicious caller supplies a genuine UUID belonging to another student/session/version. Single-column FK shortcuts are not substitutes.

## 1. users

Account owner; mutable authentication metadata; includes B.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| email | text | N | — | Trimmed lowercase email; nonblank; length <=254 |
| password_hash | text | N | — | Nonblank encoded Argon2id hash; not plaintext |
| email_verified_at | timestamptz | Y | NULL | Optional verification instant |
| disabled_at | timestamptz | Y | NULL | Blocks authentication/new work |
| last_login_at | timestamptz | Y | NULL | Last successful authentication |
| updated_at | timestamptz | N | now() | Last metadata change |

Constraints/indexes: UQ(email); CHECK(email=lower(btrim(email))); timestamps if present >= created_at; updated_at >= created_at. No role column. No FKs. Deletion restricted by profile; tokens cascade only after controlled erasure prerequisites. Email syntactic validation occurs at the API boundary; uniqueness is enforced in DB.

## 2. refresh_tokens

User-owned hashed token/rotation history; includes B.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| user_id | uuid | N | — | FK users(id), **ON DELETE CASCADE** |
| family_id | uuid | N | gen_random_uuid() | Rotation-family identifier, not a table FK |
| token_hash | text | N | — | SHA-256 of high-entropy token, no bearer token stored |
| parent_token_id | uuid | Y | NULL | Previous token in rotation chain |
| expires_at | timestamptz | N | — | > created_at |
| revoked_at | timestamptz | Y | NULL | >= created_at when present |
| used_at | timestamptz | Y | NULL | First successful rotation; >= created_at |

Constraints: UQ(token_hash); UQ(parent_token_id) (one child per non-null parent); UQ(id,user_id,family_id); composite FK `(parent_token_id,user_id,family_id) -> refresh_tokens(id,user_id,family_id)`; parent_token_id != id; used_at implies revoked_at. Parent null means root; partial UQ(family_id) WHERE parent_token_id IS NULL gives one root per family. Trigger validates parent created no later than child, same owner/family, and no cycles. Rotation locks users row and parent token, revokes/marks used and inserts one child atomically. Reuse of a used token revokes its entire family atomically. Family revocation never depends only on deleting one token. IX(user_id,family_id); IX(expires_at). Controlled purge deletes chain leaves before parents because self-FK is RESTRICT.

## 3. student_profiles

Student owner and quota serialization anchor; includes B.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| user_id | uuid | N | — | FK users(id), UQ |
| full_name | text | N | — | Nonblank, length <=200 |
| timezone | text | N | 'Asia/Kolkata' | Valid IANA zone checked against approved zone list |
| locale | text | N | 'en-IN' | Nonblank language/locale tag |
| daily_ai_budget_usd | numeric(12,6) | N | 1.000000 | >=0; service policy, not student-editable |
| updated_at | timestamptz | N | now() | >= created_at |

Constraints/indexes: UQ(user_id). Students can edit only full_name/timezone/locale through the service. No academic/history rows are deleted by profile cascade.

## 4. subjects

Shared stable catalog identity; includes B.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| subject_key | text | N | — | Immutable public key |
| title | text | N | — | Nonblank current display title |
| description | text | Y | NULL | Current summary |
| archived_at | timestamptz | Y | NULL | Hide from new selection |
| updated_at | timestamptz | N | now() | >= created_at |

Constraints/indexes: UQ(subject_key); archived_at >= created_at when present. Identity keys never recycled; referenced rows RESTRICT deletion.

## 5. topics

Shared stable topic identity; includes B.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| subject_id | uuid | N | — | FK subjects(id); immutable after publication |
| topic_id | text | N | — | Immutable globally unique public topic key; **not UUID** |
| title | text | N | — | Nonblank current display title |
| description | text | Y | NULL | Current summary |
| archived_at | timestamptz | Y | NULL | >= created_at when present |
| updated_at | timestamptz | N | now() | >= created_at |

Constraints/indexes: UQ(topic_id); UQ(id,subject_id); IX(subject_id,title,id). Topic versions snapshot display content so later title changes cannot alter historic grading.

## 6. concepts

Shared stable semantic identity; includes B.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| subject_id | uuid | N | — | FK subjects(id); immutable after publication |
| concept_id | text | N | — | Immutable globally unique public concept key; **not UUID** |
| title | text | N | — | Nonblank current display label |
| archived_at | timestamptz | Y | NULL | >= created_at when present |
| updated_at | timestamptz | N | now() | >= created_at |

Constraints/indexes: UQ(concept_id); UQ(id,subject_id); IX(subject_id,title,id). Definition lives in versioned topic_concepts. One concept can occur in multiple topic bundles, but never with a different subject identity.

## 7. topic_concepts

Immutable rubric membership and criterion; includes B and V.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| subject_id | uuid | N | — | Denormalized, constrained subject identity |
| concept_uuid | uuid | N | — | Internal concepts.id |
| display_order | integer | N | — | >=0 |
| title_snapshot | text | N | — | Nonblank versioned concept title |
| definition | text | N | — | Nonblank versioned definition |
| criterion | text | N | — | Nonblank demonstration criterion |
| evidence_guidance | text | N | — | Nonblank acceptable evidence rules |
| rubric_weight | numeric(12,6) | N | — | >0 |

Constraints: UQ(topic_uuid,content_version_id,concept_uuid); UQ(content_version_id,display_order); FK `(content_version_id,topic_uuid,subject_id) -> content_versions(id,topic_uuid,subject_id)`; FK `(concept_uuid,subject_id) -> concepts(id,subject_id)`. FK-V is also required as the explicit version membership link. Publication-only insertion; no later update/delete/insert. No extra query index beyond mandatory FK indexes.

## 8. concept_prerequisites

Immutable directed edges inside one bundle; includes B and V.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| concept_uuid | uuid | N | — | Dependent concept |
| prerequisite_concept_uuid | uuid | N | — | Concept required beforehand |
| rationale | text | Y | NULL | Optional edge explanation |

Constraints: FK-member for concept_uuid; FK `(topic_uuid,content_version_id,prerequisite_concept_uuid) -> topic_concepts(topic_uuid,content_version_id,concept_uuid)`; UQ(content_version_id,concept_uuid,prerequisite_concept_uuid); CHECK(concept_uuid != prerequisite_concept_uuid). Deferred publication trigger traverses edges to reject cycles. Publication serialization on the parent version prevents concurrent edges evading cycle checking. IX(content_version_id,prerequisite_concept_uuid,concept_uuid).

## 9. reference_explanations

Immutable reference material; includes B and V.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| concept_uuid | uuid | N | — | Bundle concept; FK-member |
| reference_key | text | N | — | Public content key, unique within version |
| explanation_text | text | N | — | Nonblank approved explanation |
| source_citation | text | Y | NULL | Attribution/source; no fetch behavior implied |
| difficulty | smallint | N | 1 | 1..5 |

Constraints: UQ(content_version_id,reference_key); FK-member. At least one reference per topic_concepts member is required at publication. Service-only answer exposure. No vector column/index or embedding model is selected in Phase 0; future retrieval storage must pin provider/model/revision/dimensions/normalization/index version before use.

## 10. misconceptions

Immutable explicit contradiction catalog; includes B and V.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| concept_uuid | uuid | N | — | Bundle concept; FK-member |
| misconception_key | text | N | — | Public content key within version |
| incorrect_claim | text | N | — | Nonblank explicit false assertion |
| correction | text | N | — | Nonblank correction |

Constraints: UQ(content_version_id,misconception_key); UQ(id,topic_uuid,content_version_id,concept_uuid); FK-member. Concept evaluations' misconception UUID arrays are checked against this exact tuple. Never infer a misconception merely from an omitted concept.

## 11. question_bank

Immutable question material; includes B and V.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| concept_uuid | uuid | N | — | Focal concept; FK-member |
| question_key | text | N | — | Public content key within version |
| question_text | text | N | — | Nonblank student-facing question |
| question_kind | text | N | 'explanation' | explanation / probe / review |
| difficulty | smallint | N | 1 | 1..5 |

Constraints: UQ(content_version_id,question_key); UQ(id,topic_uuid,content_version_id); FK-member. Questions can target a subset selected/frozen on the turn; focal concept must be in that subset. No student content CRUD.

## 12. practical_challenges

Immutable practical exercise material; includes B and V.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| concept_uuid | uuid | N | — | Focal concept; FK-member |
| challenge_key | text | N | — | Public content key within version |
| title | text | N | — | Nonblank |
| instructions | text | N | — | Nonblank task |
| submission_schema | jsonb | N | — | Object; JSON Schema for structured payload |
| success_criteria | text | N | — | Nonblank; grading remains pinned rubric-based |
| difficulty | smallint | N | 1 | 1..5 |

Constraints: UQ(content_version_id,challenge_key); UQ(id,topic_uuid,content_version_id); FK-member. Submission schema must permit a transcript-only response path for voice-only completion; no mandatory keyboard/code artifact for such tasks. A challenge-specific success condition cannot silently override the deterministic concept score.

## 13. content_versions

Sealed topic content **and rubric** version, append-only; includes B.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| topic_uuid | uuid | N | — | Topic UUID |
| subject_id | uuid | N | — | Exact topic subject |
| revision | integer | N | — | >0, monotonically increasing per topic |
| rubric_version_key | text | N | — | Nonblank globally unique immutable rubric label |
| contract_schema_version | text | N | '1.0.0' | Accepted structured-result contract version |
| scoring_policy_key | text | N | 'weighted-v1' | Phase 0 CHECK = 'weighted-v1' |
| topic_title_snapshot | text | N | — | Nonblank historical topic title |
| subject_title_snapshot | text | N | — | Nonblank historical subject title |
| bundle_sha256 | text | N | — | Canonical bundle SHA-256 |
| published_at | timestamptz | N | — | >= created_at; sealed by publication transaction |

Constraints: FK `(topic_uuid,subject_id) -> topics(id,subject_id)`; UQ(topic_uuid,revision); UQ(rubric_version_key); UQ(topic_uuid,id); UQ(id,topic_uuid,subject_id); UQ(topic_uuid,bundle_sha256). IX(topic_uuid,revision DESC). Publisher locks topic to allocate revision and prohibits late child insertion. Publication checks described in design apply to **all** version-owned children. Rubric labels should be namespaced, e.g. `physics.motion@1`; API `rubric_version` maps to rubric_version_key and `content_version` maps to this row's revision/public label, not to a mutable default.

## 14. assessment_sessions

Student-owned pinned learning session; includes B (not S, since its own id is session_id).

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| student_id | uuid | N | — | FK student_profiles(id) |
| topic_uuid | uuid | N | — | Topic inherited from version |
| content_version_id | uuid | N | — | Immutable content/rubric pin |
| evaluation_prompt_version_id | uuid | N | — | FK prompt_versions(id), purpose must be evaluation |
| idempotency_key | uuid | N | — | Client creation key scoped to student |
| input_sha256 | text | N | — | Canonical session creation payload hash |
| status | text | N | 'active' | active / completed / abandoned |
| completed_at | timestamptz | Y | NULL | Closed time, including abandonment |
| updated_at | timestamptz | N | now() | >= created_at |

Constraints: FK-V; UQ(student_id,idempotency_key); UQ(student_id,id,topic_uuid,content_version_id,evaluation_prompt_version_id); CHECK `(status='active') = (completed_at IS NULL)`; completed_at >= created_at when present. Trigger enforces prompt purpose and lifecycle; pins immutable. IX(student_id,created_at DESC,id). Final session scores are derived from the latest evaluated turn by turn_no; do not invent a second competing aggregate. A session with no evaluated turn has null derived scores.

## 15. assessment_turns

**Persisted assessment aggregate**; includes B and S.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| turn_no | integer | N | — | >0; serialized per-session sequence |
| question_id | uuid | Y | NULL | Versioned question, XOR challenge_id |
| challenge_id | uuid | Y | NULL | Versioned challenge, XOR question_id |
| target_concept_uuids | uuid[] | N | — | Frozen nonempty distinct targets; membership trigger |
| status | text | N | 'awaiting_response' | awaiting_response / ready / evaluating / evaluated / cancelled |
| accepted_ai_request_id | uuid | Y | NULL | Accepted complete evaluation proposal |
| coverage_score | numeric(20,16) | Y | NULL | 0..100; correct/full required weight *100 |
| accuracy_score | numeric(20,16) | Y | NULL | 0..100; correct/(correct+wrong)*100; nullable even after evaluation |
| uncertainty_weight | numeric(19,18) | Y | NULL | 0..1; uncertain/full required rubric weight |
| outcome | text | Y | NULL | pass / needs_review / inconclusive |
| feedback | text | Y | NULL | Nonblank when evaluated |
| scoring_policy_key | text | N | 'weighted-v1' | CHECK = 'weighted-v1'; same as bundle |
| recommended_followup_concept_uuids | uuid[] | Y | NULL | Distinct bundle members; empty array allowed once evaluated |
| evaluated_at | timestamptz | Y | NULL | >= created_at |
| updated_at | timestamptz | N | now() | >= created_at |

Constraints: FK-S; UQ(session_id,turn_no); UQ(student_id,session_id,topic_uuid,content_version_id,evaluation_prompt_version_id,id); UQ(id,challenge_id,topic_uuid,content_version_id). CHECK exactly one of question_id/challenge_id non-null. Composite FKs `(question_id,topic_uuid,content_version_id) -> question_bank(id,topic_uuid,content_version_id)` and `(challenge_id,topic_uuid,content_version_id) -> practical_challenges(id,topic_uuid,content_version_id)`; nullable ID is the sole reason either FK can skip checking.

Accepted request FK: `(accepted_ai_request_id,student_id,session_id,topic_uuid,content_version_id,evaluation_prompt_version_id,id) -> ai_request_records(id,student_id,session_id,topic_uuid,content_version_id,evaluation_prompt_version_id,turn_id)`. UQ(accepted_ai_request_id) prevents reuse. Deferred trigger also verifies request state succeeded, purpose evaluation/verification, response is this turn's sole response, complete proposal, and same primary prompt pin; a verification request uses its separately pinned verification prompt. No request for another response can win.

For evaluated status, accepted request, coverage, uncertainty, outcome, feedback, follow-up array and evaluated_at must be non-null; accuracy may be null only as defined by its zero denominator. For every other status all aggregate fields including accuracy and accepted request must be null. Deferred trigger enforces full target-set evaluation coverage, no extra concepts, exact aggregate values, and required response/submission presence. Array triggers validate target/follow-up UUIDs against this bundle and question/challenge focal target. `target_concept_uuids` is frozen before response and cannot be changed thereafter. IX(student_id,evaluated_at DESC,id) WHERE status='evaluated'; PIX(session_id,status) WHERE status IN ('ready','evaluating').

## 16. student_responses

Immutable submitted evidence; includes B and T.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| idempotency_key | uuid | N | — | Submission key scoped to student |
| response_text | text | N | — | Nonblank authoritative transcript/text, <=100000 characters |
| input_mode | text | N | — | text / voice |
| transcript_confirmed_at | timestamptz | Y | NULL | Voice transcript confirmation; >= created_at if present |
| response_sha256 | text | N | — | SHA-256 of exact UTF-8 response_text |
| submitted_at | timestamptz | N | now() | >= created_at |

Constraints: FK-T; UQ(turn_id); UQ(student_id,idempotency_key); UQ(student_id,session_id,topic_uuid,content_version_id,evaluation_prompt_version_id,turn_id,id). Trigger checks text hash and lifecycle. Voice requires transcript_confirmed_at not null and <= submitted_at; text requires it null. For voice submission set created_at, confirmation and submitted_at consistently in the same server clock domain; no later editing to satisfy the check. Audio binaries are not stored; confirmation can occur via voice control without requiring typing. IX(student_id,submitted_at DESC,id).

## 17. concept_evaluations

Immutable accepted per-target classification; includes B and R.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| concept_uuid | uuid | N | — | Evaluated bundle target; FK-member |
| label | text | N | — | demonstrated / contradicted / not_demonstrated / uncertain |
| evidence_quote | text | Y | NULL | Literal nonblank response substring if present |
| explanation | text | N | — | Nonblank, <=4000 characters; safe rationale |
| misconception_uuids | uuid[] | N | '{}' | Distinct misconception UUIDs for same concept/version |
| requires_verification | boolean | N | false | Provider signal; not self-reported confidence |
| rubric_weight | numeric(12,6) | N | — | >0, copied exactly from topic_concepts |
| evaluated_at | timestamptz | N | — | Exactly parent turn.evaluated_at |

Constraints: FK-R; FK-member; UQ(turn_id,concept_uuid); UQ(id,student_id,topic_uuid,content_version_id,concept_uuid); CHECK label in four-value set; demonstrated/contradicted require quote; other labels allow null. CHECK label='contradicted' OR cardinality(misconception_uuids)=0. Trigger validates quote against response, misconception array membership, concept in turn target set, exact weight, and evaluated_at. Complete set is inserted only within finalization; cannot append concepts to a sealed assessment. IX(student_id,concept_uuid,content_version_id,evaluated_at DESC,id). AI request provenance is reached through parent turn's accepted request, never ambiguous per-row “latest.”

## 18. confidence_records

Immutable self-report, not an AI confidence score; includes B and T.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| concept_uuid | uuid | N | — | Bundle target; FK-member |
| phase | text | N | — | pre / post |
| confidence_rating | smallint | N | — | Integer 1..5 |
| recorded_at | timestamptz | N | now() | >= created_at |

Constraints: FK-T; FK-member; UQ(turn_id,concept_uuid,phase). Trigger requires target membership, pre before response submission, post after evaluation, and immutable ownership. IX(student_id,recorded_at DESC,id). A missing self-report is absent, never imputed to zero.

## 19. student_concept_mastery

Student-owned derived cache scoped to a specific concept/rubric; includes B and M.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| algorithm_version | text | N | 'mastery-v1' | CHECK = 'mastery-v1' |
| total_weight | numeric(24,6) | N | 0 | >=0 |
| earned_weight | numeric(24,6) | N | 0 | 0..total_weight |
| evidence_count | bigint | N | 0 | >=0 |
| scored_evidence_count | bigint | N | 0 | 0..evidence_count |
| mastery_score | numeric(7,6) | Y | NULL | 0..1; null iff total_weight=0 |
| state | text | N | 'unknown' | unknown / developing / mastered |
| last_evaluated_at | timestamptz | Y | NULL | Maximum evidence evaluation instant |
| updated_at | timestamptz | N | now() | >= created_at |

Constraints: FK student_id -> student_profiles(id); FK-member; UQ(student_id,concept_uuid,content_version_id); UQ(id,student_id,topic_uuid,content_version_id,concept_uuid). Trigger recomputes sums/state/counts from evidence, rejects user-written totals, and enforces null last_evaluated_at iff evidence_count=0. State rule in design; unknown iff total_weight=0. IX(student_id,state,updated_at DESC,id). Personal deletion via controlled erasure only.

## 20. mastery_evidence

Immutable accepted learning observation; includes B and M.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| mastery_id | uuid | N | — | Same owner/concept/version mastery row |
| concept_evaluation_id | uuid | N | — | Accepted evaluation source |
| effective_weight | numeric(12,6) | N | — | >=0; zero iff uncertain |
| earned_weight | numeric(12,6) | N | — | 0..effective_weight; nonzero only demonstrated |
| observed_at | timestamptz | N | — | Exactly source evaluated_at |

Constraints: FK-M; FK `(concept_evaluation_id,student_id,topic_uuid,content_version_id,concept_uuid) -> concept_evaluations(id,student_id,topic_uuid,content_version_id,concept_uuid)`; UQ(concept_evaluation_id). Trigger validates source label/weights and observation timestamp; deferred validator verifies mastery cache exactly. IX(mastery_id,observed_at,id). A source cannot be counted twice, even through a different mastery UUID.

## 21. challenge_submissions

Immutable structured practical response; includes B and R.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| challenge_id | uuid | N | — | Exact challenge on this turn |
| submission_payload | jsonb | N | '{}' | Object validated against pinned challenge schema |
| submitted_at | timestamptz | N | — | Exactly response.submitted_at |

Constraints: FK-R; composite FK `(turn_id,challenge_id,topic_uuid,content_version_id) -> assessment_turns(id,challenge_id,topic_uuid,content_version_id)`; UQ(response_id); UQ(turn_id). No separate solution-text copy: student_responses.response_text is authoritative for transcript evidence. Payload cannot silently introduce grading evidence absent from that text; the service's canonical submission transcript must include any assessable structured content before hashing/submission. Schema validation and required row for challenge turns are deferred checks. No duplicate outcome field; result is parent turn aggregate. IX(student_id,submitted_at DESC,id).

## 22. review_schedules

Student-owned derived due state; includes B and M.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| mastery_id | uuid | N | — | Scoped mastery record; FK-M |
| algorithm_version | text | N | 'review-v1' | CHECK = 'review-v1' |
| due_at | timestamptz | N | — | Next due instant |
| interval_days | integer | N | 1 | 1..180 |
| success_streak | integer | N | 0 | >=0 |
| last_attempted_at | timestamptz | Y | NULL | Null before first review |
| paused_at | timestamptz | Y | NULL | User pause, >= created_at |
| updated_at | timestamptz | N | now() | >= created_at |

Constraints: FK-M; UQ(mastery_id); UQ(id,student_id,topic_uuid,content_version_id,concept_uuid); due_at >= created_at; last_attempted_at null or <= due_at. Schedule initialization/updates follow design; mutable identity columns forbidden. PIX(student_id,due_at,id) WHERE paused_at IS NULL. Pausing hides due work but does not discard history or reset mastery.

## 23. review_attempts

Immutable record of applying an accepted evaluation to a schedule; includes B and M.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| schedule_id | uuid | N | — | Exact same owner/concept/version schedule |
| concept_evaluation_id | uuid | N | — | Exact same owner/concept/version evaluation |
| previous_due_at | timestamptz | N | — | Locked schedule's previous due time |
| previous_interval_days | integer | N | — | 1..180 |
| next_due_at | timestamptz | N | — | attempted_at + new interval *24h |
| next_interval_days | integer | N | — | 1..180 |
| previous_success_streak | integer | N | — | >=0 |
| next_success_streak | integer | N | — | >=0 |
| attempted_at | timestamptz | N | — | Exactly evaluation.evaluated_at |

Constraints: FK `(schedule_id,student_id,topic_uuid,content_version_id,concept_uuid) -> review_schedules(id,student_id,topic_uuid,content_version_id,concept_uuid)`; FK `(concept_evaluation_id,student_id,topic_uuid,content_version_id,concept_uuid) -> concept_evaluations(id,student_id,topic_uuid,content_version_id,concept_uuid)`; UQ(concept_evaluation_id); CHECK(next_due_at>attempted_at). Trigger verifies schedule was not paused, algorithm transition, locked prior values, canonical order, matching mastery evidence existence, and schedule update in same transaction. IX(schedule_id,attempted_at,id). Student-reported success alone is never sufficient.

## 24. prompt_versions

Shared immutable prompt/template and output schema; includes B.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| prompt_key | text | N | — | Public template family key |
| version | integer | N | — | >0 |
| purpose | text | N | — | evaluation / verification |
| template_text | text | N | — | Nonblank complete template |
| output_schema | jsonb | N | — | Object, versioned structured-output schema |
| contract_schema_version | text | N | '1.0.0' | Nonblank and compatible with content bundle |
| template_sha256 | text | N | — | Canonical template + schema + purpose hash |
| published_at | timestamptz | N | — | >= created_at |

Constraints: UQ(prompt_key,version); UQ(prompt_key,template_sha256); IX(purpose,published_at DESC,id). Hash checked on insertion. All fields immutable, including purposes and schema. No mutable current-prompt pointer. New sessions select a compatible published evaluation prompt; optional verification selects/pins a compatible verification row per request. This Phase 0 assessment ledger does not pretend to specify every future STT/TTS/embedding operation schema.

## 25. ai_request_records

Student-owned durable physical attempt, quota reservation and recoverable proposal; includes B and R.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| idempotency_key | uuid | N | — | Stable key for this physical attempt |
| attempt_no | integer | N | — | >0, allocated under turn lock |
| purpose | text | N | 'evaluation' | evaluation / verification |
| prompt_version_id | uuid | N | — | FK prompt_versions(id), actual prompt for this call |
| parent_request_id | uuid | Y | NULL | Optional prior evaluation/attempt used for verification/retry |
| provider | text | N | — | gemini / openai; Gemini primary, OpenAI selective verification/fallback |
| requested_model | text | N | — | Nonblank exact configured model identifier, no guessed default |
| generation_parameters | jsonb | N | — | Object; immutable bounded parameters, including output token ceiling |
| input_sha256 | text | N | — | Immutable canonical request/context hash |
| pricing_snapshot | jsonb | N | — | Object: USD rates, token unit, rate revision, allowed charge categories |
| reserved_usd | numeric(18,8) | N | — | >0, conservative maximum charge |
| budget_limit_snapshot_usd | numeric(12,6) | N | — | >=0 policy at admission |
| quota_date | date | N | — | UTC date of reservation; immutable |
| state | text | N | 'reserved' | reserved / dispatched / unknown / succeeded / failed / cancelled |
| lease_token | uuid | Y | NULL | Fencing token for dispatched worker |
| lease_expires_at | timestamptz | Y | NULL | Claim expiry, not permission to release unknown spend |
| dispatched_at | timestamptz | Y | NULL | >= created_at |
| finished_at | timestamptz | Y | NULL | >= created_at; terminal time |
| provider_request_id | text | Y | NULL | Nonblank provider correlation/request identifier |
| validated_output | jsonb | Y | NULL | Object: persisted validated complete provider proposal |
| error_code | text | Y | NULL | Sanitized stable error identifier |
| processing_time_ms | bigint | Y | NULL | >=0; elapsed provider processing/observation time |
| updated_at | timestamptz | N | now() | >= created_at |

Constraints: FK-R; FK prompt_version_id -> prompt_versions(id); UQ(student_id,idempotency_key); UQ(turn_id,attempt_no); UQ(provider,provider_request_id) for non-null IDs; UQ(id,student_id,session_id,topic_uuid,content_version_id,evaluation_prompt_version_id,turn_id); UQ(id,student_id,quota_date); UQ(id,response_id). Parent FK `(parent_request_id,response_id) -> ai_request_records(id,response_id)`; CHECK(parent_request_id != id); trigger rejects cycles, requires earlier attempt_no, same immutable response and compatible pins. Verification requires parent_request_id, OpenAI provider and prompt purpose verification; evaluation requires prompt_version_id=evaluation_prompt_version_id and evaluation purpose. All prompts' contract schema versions must match content version. A retry can reference a known failed parent; unresolved attempts are never silently retried.

Local checks: state reserved -> lease pair/dispatched_at/finished_at/output/error null; dispatched/unknown -> non-null lease pair and dispatched_at, finished_at/output null; terminal states -> finished_at non-null. Lease fields always both null or both non-null; if set, lease_expires_at > dispatched_at. A cancelled never-dispatched row may have null lease/dispatched_at. succeeded iff validated_output non-null; failed requires error_code non-null; error_code is null for succeeded/reserved/dispatched; unknown/cancelled may carry a reason. processed timing is non-null for succeeded/failed; state unknown may have unknown timing. quota_date equals `(created_at AT TIME ZONE 'UTC')::date` at admission. Context, reservation, pricing, provider/model/parameters never change. After terminal settlement, row immutable except retention may scrub validated_output only after learning finalization and the approved retention interval; the scrub procedure must preserve state and provenance hash and explicitly relax the output-presence check without permitting a new finalization. **Phase 0 default: retain validated_output while account is active; do not implement scrubbing until that revised check is specified.**

Deferred terminal-log count invariant and worker fencing are specified in the design. `validated_output` must satisfy ProviderAssessment structure and exact target set; finalization resolves public keys into relational evaluations. IX(student_id,quota_date,state); PIX(created_at,id) WHERE state='reserved'; PIX(lease_expires_at,id) WHERE state IN ('dispatched','unknown'); IX(turn_id,created_at,id).

## 26. ai_usage_logs

Immutable final settlement per physical request; includes B.

| Column | Type | Null | Default | Meaning / local constraint |
|---|---|---|---|---|
| request_id | uuid | N | — | Settled ai_request_records.id |
| student_id | uuid | N | — | Must match request owner |
| quota_date | date | N | — | Must match request's original reservation day |
| actual_model | text | Y | NULL | Actual resolved provider model; null only if not supplied/no call |
| input_tokens | bigint | N | 0 | >=0; noncached input only, normalized to disjoint categories |
| output_tokens | bigint | N | 0 | >=0 |
| cache_read_tokens | bigint | N | 0 | >=0 |
| cache_write_tokens | bigint | N | 0 | >=0 |
| cost_usd | numeric(18,8) | N | — | >=0; actual or conservatively reconciled charge, never omitted on failure |
| cost_source | text | N | — | provider / calculated / confirmed_zero / reconciled |
| reservation_exceeded | boolean | N | false | Must equal cost_usd > request.reserved_usd |
| occurred_at | timestamptz | N | — | Provider event time or documented observed time |
| redacted_usage_metadata | jsonb | N | '{}' | Object; allowlisted usage counters/receipt metadata only |

Constraints: composite FK `(request_id,student_id,quota_date) -> ai_request_records(id,student_id,quota_date)`; UQ(request_id). Provider/model/rate provenance comes from the immutable request; no duplicated mutable rate fields. Confirmed_zero requires all token counts/cost zero. Null actual_model allowed only with confirmed_zero or reconciled source when model is genuinely unknown; do not fabricate it. Trigger verifies cost-source rules, reservation_exceeded flag, terminal request state, and settlement atomicity. Cost is rounded **up** to eight decimal USD places for calculated conservative accounting, using the exact pinned rate snapshot and disjoint token categories; provider-reported actual billed cost is preserved to that precision and raw allowed receipt retained. IX(student_id,quota_date,created_at,id); IX(occurred_at,id). `occurred_at` may precede ingestion `created_at`; it must not be checked >= created_at.

## Cross-table enforcement inventory

The following are required future database triggers/procedures, not application-only promises. They supplement the FKs/checks above, with immutable inputs wherever possible.

| Invariant | Required enforcement / timing |
|---|---|
| Ownership and context | Immediate composite FKs; all context columns NOT NULL except optional scalar link IDs |
| Stable public key and subject assignments | BEFORE UPDATE guard on catalog identities once published; public keys always immutable |
| Bundle publication | Restricted atomic publisher; parent lock; deferred complete membership/reference/hash/acyclicity validation; reject any subsequent child insert/update/delete |
| Prompt immutability and compatibility | Insert validator; UPDATE/DELETE denial; session/request prompt-purpose and schema compatibility checks |
| Session/turn/response lifecycle | Row locks and guarded transitions; terminal turn immutability; one response/turn; challenge response completeness at commit |
| Array referential integrity | Validate target/follow-up members and misconception UUIDs on INSERT; lock referenced version/member rows; published catalogs cannot disappear |
| Literal evidence | Validate nonblank quote substring and label restrictions against immutable response text |
| Accepted assessment | Deferred turn aggregate validator verifies one evaluation per target, accepted request/source response, numeric formulas, timestamps and allowed statuses |
| Mastery identity and sums | FK-M and evaluation context FK plus deferred exact recomputation from append-only evidence under mastery lock |
| Review provenance and transitions | Schedule/evaluation composite FKs, matching mastery evidence, schedule lock, deterministic interval transition and canonical ordering |
| AI reservations and settlement | Profile serialization lock; unique idempotency and provider IDs; fenced claims; exact terminal/log count; immutable settlement |
| Erasure | Narrow service procedure, quiescence and dependency-ordered deletion; no ordinary client bypass of immutability/RLS |

JSONB/arrays do not replace the relational ownership/session/turn/topic/rubric/mastery keys. They are used only for bounded ordered sets, schema documents, submission payloads, provider proposals, and vendor-specific metadata. Their validators are mandatory migration acceptance criteria.

## Contract mapping and current limitations

- API `assessment_id` = assessment_turns.id; `response_id` = student_responses.id; `session_id` = assessment_sessions.id. Public `topic_id`/`concept_id` map to the stable catalog text keys. API `user_id` is not student_profiles.id.
- API `operation_id` is the UUID of the **root ai_request_records row** for the logical evaluation operation. That root is also its first physical attempt. All retry/verification rows reference their predecessor via parent_request_id and resolve to the same root; polling the root derives logical status from the tree and turn's accepted aggregate. Enforce a partial UNIQUE(turn_id) WHERE parent_request_id IS NULL so a turn has one root. Child request IDs are physical attempt IDs, not newly exposed logical operations. A failed first attempt does not mean the logical operation failed if an explicitly authorized retry exists; an unresolved/unknown attempt must not report completion. This uses the requested table without an extra operations table.
- Provider labels/evidence/explanation/misconception keys/verification flag map to concept_evaluations after validation and public-key resolution. There is no additional classifier-confidence field absent from the current contract.
- Coverage, accuracy and uncertainty preserve the repository formulas, including nullable accuracy. `processing_time_ms`, provider, actual model, and prompt version are obtained from the accepted request/usage/prompt joins. Follow-up UUIDs serialize back to stable concept keys.
- Assessment-only AI requests are fully specified here. Future independent STT/TTS, embeddings, retrieval-index storage, dynamic question generation or standalone operations require explicit schema extensions and migration approval; this design does not claim those app features exist.
- The emerging API document contains illustrative non-UUID challenge/operation examples and client success fields. Database constraints remain authoritative: resource IDs are UUID, and review outcomes are derived from accepted evaluations, never trusted from client `success=true`. API alignment is a follow-up outside these three-file edits.
- Existing foundation contracts use floating-point DTO values with tolerance; persistence uses exact numeric calculations and sufficiently precise serialization. No schema, migration, trigger, RLS policy, procedure, or validator described here has been implemented or executed.

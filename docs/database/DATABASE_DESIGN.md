# Phase 0 — Database design

## 1. Scope and status

This is a database specification, not an implementation. Target: PostgreSQL 16+ (a supported subset of the architecture's PostgreSQL 15+ baseline); future schema evolution uses SQLAlchemy 2/Alembic. No application, SQL migration scripts, seed execution, API integration, admin functionality, or deployment is included.

**Entity-count discrepancy:** the request says “27” but explicitly names **26** entities. All 26 named entities are specified here, in `DATA_DICTIONARY.md`, and in the Mermaid diagram in `ER_DIAGRAM.md`. No invented 27th table and no separate `assessments` table are introduced. A future 27th entity requires clarification.

| Area | Entities |
|---|---|
| Identity | users, refresh_tokens, student_profiles |
| Curriculum | subjects, topics, concepts, topic_concepts, concept_prerequisites, reference_explanations, misconceptions, question_bank, practical_challenges, content_versions |
| Assessment | assessment_sessions, assessment_turns, student_responses, concept_evaluations, confidence_records |
| Learning history | student_concept_mastery, mastery_evidence, challenge_submissions, review_schedules, review_attempts |
| AI operations | prompt_versions, ai_request_records, ai_usage_logs |

`DATA_DICTIONARY.md` is authoritative for columns, local constraints, exact composite foreign keys, and indexes. This document defines transactional and cross-row behavior. The diagram summarizes relationships rather than duplicating every column.

## 2. Identity, naming, time, and ownership

- **Every table has `id uuid NOT NULL PRIMARY KEY DEFAULT gen_random_uuid()`**, including join tables, version records, evidence, attempts, and usage logs. Natural/composite identifiers are additional unique constraints, never replacement primary keys.
- `topics.topic_id` and `concepts.concept_id` are immutable, globally unique **public string content keys** (for example `physics.motion` and `physics.velocity`). All relational foreign keys use UUID columns named `topic_uuid` and `concept_uuid`. Resolve the public key once; never join on a display name. Keys are never recycled, including after archival.
- All instants use `timestamptz`; database connections and serialized timestamps use UTC, with API timestamps ending in `Z`. A `date` is used only for a deliberately defined UTC quota day. An IANA time-zone preference affects display, not stored instants or quota boundaries.
- `users` is the account/authentication identity. `student_profiles.id` is the student identity; its `user_id` is unique. There is no admin role, admin account type, admin table, or administrative product workflow. Deployment-time content publication and migration credentials are infrastructure privileges, not product roles.
- Shared curriculum/prompt rows have no student owner. All personal records have a required `user_id` or `student_id`, directly or via a required ownership chain. Redundant ownership/context columns are constrained by composite FKs, not trusted because they came from the same API request.
- Student-facing code cannot choose its effective student identity. The authenticated user maps to exactly its profile. Service writes derive identities from locked parent rows.
- Personal tables use row-level security (RLS), enabled and forced for non-owner runtime roles, with both `USING` and `WITH CHECK`. For `users`/`refresh_tokens`, compare `user_id`/`id` with the transaction-local authenticated user; for student tables, compare `student_id` (or profile `user_id`) through `student_profiles`. The trusted server sets that identity with transaction-local settings after authentication; never expose arbitrary SQL or allow clients to set it. Workers use a separately scoped service identity. UUID secrecy is not authorization.
- Student clients have no direct write privilege on evaluations, scores, mastery, usage, or prompts. Shared published learning content is read-only. Rubrics, reference answers, prompt bodies, and raw provider payloads are service-only; expose selected projections rather than blanket table access.

## 3. Immutable content and rubric versions

### 3.1 Atomic topic bundles

`content_versions` represents one **sealed topic bundle and rubric revision**. Its UUID is both the content pin and the rubric pin. There is deliberately no independent mutable “current rubric” lookup. `rubric_version_key` is a unique human-readable version label; changing any grading criterion, weight, reference, misconception, question, challenge, prerequisite edge, definition, scoring policy, or snapshot title requires a new bundle UUID/revision/key.

The immutable bundle comprises:

1. `content_versions`: topic/subject display snapshots, rubric contract schema version, deterministic scoring-policy key, revision, canonical bundle hash, publication time.
2. `topic_concepts`: exact concept membership, concept definition/label snapshots, positive rubric weight, criterion and evidence guidance.
3. `concept_prerequisites`: directed prerequisites between concepts in this same bundle.
4. `reference_explanations`, `misconceptions`, `question_bank`, `practical_challenges`: version-scoped learning and assessment material.

The manifest hash is SHA-256 of a documented canonical serialization (UTF-8, sorted object keys and child arrays by stable public key, decimal weights serialized as fixed six-place strings, no UUIDs or publication timestamps). It detects changed content; it does not replace FKs. Publish all rows in one transaction with a preallocated version UUID. A deferred publication constraint validates nonempty membership, positive total weight, schema validity, required references, content hash, and acyclic prerequisites at commit. The service computes canonical bytes; the publication validator recomputes/verifies their hash using the same specified canonicalization. Future implementation must test canonicalization test vectors.

There is no mutable draft version in these tables: authoring occurs outside the runtime database. After the publication transaction, deny UPDATE/DELETE on the version and all children; enforce this with triggers in addition to grants. Insertion of more children into an already sealed version is also prohibited. A transaction-scoped publication procedure inserts the entire bundle and seals it; ordinary runtime roles cannot invoke it. `published_at` is non-null at commit; it is not a loophole permitting later edits.

Each concept needs at least one reference explanation per bundle. Questions and challenges each identify one focal concept belonging to that bundle. Each turn freezes a nonempty `target_concept_uuids` array validated against bundle membership. Exactly those targets receive evaluations; the coverage denominator remains the **whole bundle rubric**. Untargeted concepts are unassessed, not automatically `not_demonstrated`. Prerequisites in Phase 0 are intra-topic; cross-topic prerequisites are explicitly not inferred from unenforced JSON.

### 3.2 Stable identities versus historical truth

`subjects`, `topics`, and `concepts` are long-lived identities with mutable current display labels and archival timestamps. Topic-to-subject and concept-to-subject identity assignments cannot change once published. Versioned definition/label snapshots preserve historic meaning. A concept key retains its semantic identity: if the concept itself changes meaning, create a new concept UUID/public key, not just a new title.

New sessions select the highest published revision for an unarchived topic under a transaction and pin its UUID. Existing sessions never follow “latest.” Retiring a topic stops new sessions but does not invalidate old pins. No content row is hard-deleted once published, even if unreferenced.

### 3.3 Prompt pins

`prompt_versions` stores immutable prompt text, structured-output JSON schema, purpose, version, and SHA-256. Sessions pin `evaluation_prompt_version_id`; turns and requests repeat it with composite consistency constraints. A new template, output schema, or interpretation requires a new prompt row. Requests also pin the requested provider, exact model identifier and generation parameters, and log the actual resolved model in usage. Never overwrite a model name or price snapshot to make historical data look current. No provider credentials are stored.

## 4. Assessment aggregate and grading contract

### 4.1 Aggregate location and lifecycle

**The assessment aggregate lives on `assessment_turns`.** It contains the accepted AI request UUID, coverage score, accuracy score, uncertainty fraction, outcome, feedback, scoring-policy key, follow-up concept UUIDs, and evaluation timestamp. Public `assessment_id` maps directly to this turn UUID; no extra UUID/table is needed. There is no separate `assessments` table. `student_responses` stores the immutable submitted evidence, not a competing score.

A session belongs to one student, one topic bundle/rubric, and one evaluation prompt version. A turn inherits all four pins and has exactly one question or practical challenge. Exactly one immutable response is allowed per turn. A student revision creates a new turn rather than mutating prior evidence. A challenge turn also requires exactly one `challenge_submissions` row for that response.

Turn lifecycle: `awaiting_response -> ready -> evaluating -> evaluated`; `awaiting_response`, `ready`, or `evaluating` may become `cancelled`. Failed/unknown provider requests leave a turn `evaluating` until a safe retry or explicit cancellation. On response submission, lock the turn, validate that its session is active and context matches, insert the response (and challenge payload if applicable), and change to `ready` atomically. Reservation changes `ready` to `evaluating`. A retry leaves it `evaluating`. A terminal evaluated turn is immutable. Cancellation never removes a charge and never automatically releases an in-flight reservation.

Session lifecycle: `active -> completed|abandoned`; a completed session requires at least one evaluated turn and no nonterminal turns. Abandonment atomically cancels nonterminal turns but unresolved AI requests remain reconcilable. Late results cannot reopen a cancelled turn or closed session. Session closure locks its row; turn creation/finalization checks that row under the same locking protocol.

### 4.2 Per-concept output

For every member of the turn's immutable target set, produce exactly one `concept_evaluations` row; every target must belong to the pinned `topic_concepts`. The allowed `label` values are exactly:

| Label | Meaning | Aggregate credit | Mastery evidence weight |
|---|---|---:|---:|
| `demonstrated` | Submitted evidence satisfies the pinned criterion | Full rubric weight | Rubric weight |
| `contradicted` | Evidence explicitly conflicts with the criterion | 0 | Rubric weight |
| `not_demonstrated` | Interpretable evidence does not establish the concept; absence is not a contradiction | 0 | Rubric weight |
| `uncertain` | Evidence cannot be reliably judged or is ambiguous | 0 | 0 |

AI output follows the repository's `ProviderAssessment` contract: public `concept_id`, one of the four labels, nullable `evidence_quote`, `explanation`, `misconception_ids`, and `requires_verification`. It cannot author authoritative numeric scores, rubric weights, ownership UUIDs, or mastery. Resolve output keys against the pinned bundle and target set; reject duplicates, omissions, unknown concepts, unknown labels, or schema/version mismatch. Do not silently convert malformed output into `uncertain`. There is no invented evaluator-confidence threshold. For `demonstrated`/`contradicted`, a nonblank literal substring of the persisted `response_text` is required. For other labels a quote is optional, but if supplied must still be a literal nonblank substring. Misconception keys must resolve to this same concept/bundle and are allowed only with `contradicted`; missing demonstration is not a misconception. Store resolved UUIDs in `misconception_uuids`, enforcing array membership by a database trigger, since arrays cannot have ordinary element FKs. Preserve a safe explanation, not private chain-of-thought. A `requires_verification` item may trigger selective OpenAI verification after Gemini, never automatic dual calls; any billable verification is a separate reserved request. The accepted proposal must contain a complete target set after verification. Exact provider model capabilities are deliberately not selected in this schema specification.

All provider proposals are untrusted input. The future finalization procedure performs schema validation and deterministic normalization before any accepted evaluation rows are committed.

### 4.3 Deterministic scoring and uncertainty

Use exact PostgreSQL `numeric`, never binary floating point. For the pinned rubric, let `W = sum(rubric_weight)` over **all** bundle concepts, `D = sum(rubric_weight for label demonstrated)`, `C = sum(rubric_weight for label contradicted)`, and `U = sum(rubric_weight for label uncertain)` over evaluated targets. Publication guarantees `W > 0`.

- `coverage_score = 100 * D / W`; range `[0,100]`; null if denominator is zero (defensive contract rule; published bundles prohibit it).
- `accuracy_score = 100 * D / (D+C)`; range `[0,100]`; **NULL when `D+C=0`**. Missing/uncertain evidence does not become incorrect evidence. Unassessed additional dimensions stay null; no invented fluency/style score is persisted.
- Persist both scores as `numeric(20,16)` rounded to 16 decimal places, and uncertainty as `numeric(19,18)` rounded to 18 places, retaining the repository contract's `1e-7` absolute tolerance. Round UI display separately. A response demonstrating weight 1 of a four-weight rubric has coverage 25 and accuracy 100, not complete mastery.
- **`uncertainty_weight = round(U / W, 18)`**; range `[0,1]`. It is the **fraction of total rubric weight judged uncertain**, not a penalty multiplier, not `1 - confidence`, and not a count fraction.
- `outcome = inconclusive` if unrounded `U/W > 0.250000`; otherwise `pass` if unrounded `D/W >= 0.800000`; otherwise `needs_review`.
- Decisions use exact unrounded ratios; rounding is only for persisted/displayed numbers. PostgreSQL numeric `round` (ties away from zero) defines rounding. All uncertain gives score `0`, uncertainty `1`, outcome `inconclusive`, and no positive/negative mastery contribution. A zero score with inconclusive outcome must not be presented as proven lack of knowledge.
- Contradictions receive no credit; there are no hidden negative scores. Missing demonstration is explicit and gets zero, while ambiguity is distinguishable and does not lower mastery.
- Example: weights `[4,3,2,1]` with labels `[demonstrated,contradicted,not_demonstrated,uncertain]` give `40.0000`, `0.100000`, `needs_review`. Weights `[1,3]` with `[demonstrated,uncertain]` give `25.0000`, `0.750000`, `inconclusive`.

Finalization locks the session/turn/request, verifies a successful validated request for the exact response and pins, inserts the complete evaluation set, writes the aggregate, inserts mastery evidence, updates mastery and review state, then marks the turn evaluated in **one transaction**. A deferred constraint trigger recomputes the aggregate and exact rubric membership; CHECK constraints alone cannot enforce a cross-row sum. No committed partial evaluation set is legal. Exactly one accepted request per turn can win; racing successes remain billable request records but cannot create duplicate learning effects.

## 5. Mastery and spaced review

- `student_concept_mastery` is unique on `(student_id, concept_uuid, content_version_id)`. Mastery is deliberately **rubric-version scoped**, not silently blended across changed criteria or across topics. The composite FK to `topic_concepts` fixes topic/rubric/concept membership. A new content revision starts a new mastery record; cross-version migration is outside Phase 0.
- `mastery_evidence` is append-only and unique per `concept_evaluation_id`. It binds the evaluation to the same student's same concept, topic and rubric mastery row via composite FKs. All four labels get an evidence row for traceability. `effective_weight` equals the rubric weight for demonstrated/contradicted/not_demonstrated and zero for uncertain; `earned_weight` equals that weight only for demonstrated.
- Deterministic `mastery-v1`: `total_weight = sum(effective_weight)`, `earned_weight = sum(earned_weight)`, `evidence_count = count(all evidence)`, `scored_evidence_count = count(weight > 0)`. `mastery_score = NULL` when total weight is zero, else `round(earned_weight/total_weight,6)`. State is `unknown` for zero weight, `mastered` when the exact ratio is at least `0.8` with at least three scored observations, otherwise `developing`. This is a historical performance summary, not a psychometrically calibrated probability.
- Lock the mastery row before append/recompute; create with unique-conflict handling and then lock. Evidence insertion, totals, last observation, and schedule updates are atomic. A replay of the same evaluation is a no-op, not another sample. `last_evaluated_at` is the maximum accepted evaluation timestamp, not arrival order.
- `review_schedules` has exactly at most one row per mastery record. On first evidence create a schedule with `due_at = evaluated_at + 1 day`, interval `1`, streak `0`. Uncertain initial evidence also schedules follow-up, without implying failure.
- Subsequent evidence not associated with a review attempt updates mastery only; it does not quietly count as a completed review. A `review_attempts` row points to an accepted evaluation of the same student/concept/version and the exact schedule. An evaluation can complete at most one review attempt.
- Deterministic `review-v1`: demonstrated -> streak + 1 and interval `min(180, max(1, old_interval * 2))` days; contradicted/not_demonstrated -> streak `0`, interval `1`; uncertain -> streak unchanged, interval `1`. `due_at = attempted_at + interval days`, where a day is 24 UTC hours. `attempted_at` equals the accepted evaluation time. Store old/new intervals and old/new due times on the attempt. Lock schedule and enforce nondecreasing attempt timestamps; break equal timestamps by UUID ordering. Earlier arrivals must be replayed in canonical order before updating the derived schedule, not applied out of order. Prefer the service's serialized finalization order; do not backdate timestamps.
- Review scheduling never alters assessment scores. Self-reported confidence is separate in `confidence_records`; it never changes grading or mastery. Pre/post records can be compared for calibration without conflating self-belief with evaluator confidence.

## 6. AI request reservations, idempotency, and transaction boundaries

### 6.1 No network call inside a transaction

There is no distributed transaction with the external provider. The required workflow is **reserve/commit -> dispatch outside the database -> reconcile/finalize in short database transactions**. Never hold row locks, connections with open transactions, or a retry transaction across a provider call.

`ai_request_records` is the durable work/reservation queue, one row per intended **physical provider attempt**. The root row UUID also serves as the API's logical `operation_id`; retry/verification child rows follow `parent_request_id` back to that root, and polling derives operation status from the request tree and accepted turn. One root is allowed per turn. `ai_usage_logs` is the immutable final settlement, at most one row per request. A retry that can result in another charge needs a new request UUID and reservation; transport retries must be disabled unless they are separately recorded or the provider guarantees idempotency for the identical request. Neither a local idempotency key nor a worker lease alone guarantees exactly-once external execution.

### 6.2 Admission and concurrency

1. Authenticate and resolve the student. Acquire `student_profiles FOR UPDATE` first. The profile is the per-student serialization anchor for reservations, settlements, finalization and erasure. Workers for that student use the same order. Lock session, turn, request, then mastery rows in UUID order, then review schedules in UUID order. Refresh-token rotation uses the user row separately and does not mix lock orders.
2. Reuse an existing `(student_id, idempotency_key)` request if its canonical input hash matches. Different payload with the same key is a conflict. Key/hash include response bytes, content/rubric UUID, prompt UUID, provider/model, parameters, and attempt number. A retry of the HTTP submission reuses the row; a new physical attempt uses a new key/attempt number.
3. Set immutable `quota_date` to the UTC date at reservation and snapshot the per-day limit. For that date calculate `charged = SUM(ai_usage_logs.cost_usd)` plus `held = SUM(reserved_usd for requests in reserved|dispatched|unknown)`. Both queries filter by student and immutable quota date. Admit only when `charged + held + proposed_reservation <= student_profiles.daily_ai_budget_usd`. No separate counters can drift. All admissions and settlements serialize on the profile row, including reconciliation, so two requests cannot both spend the same remaining allowance.
4. Reserve a conservative upper bound computed from the immutable rate snapshot, token ceilings, and permitted cache/tool charges. Phase 0 requests are bounded text evaluations; provider-side tools or unbounded charges are not allowed. Store the rate snapshot and `reserved_usd`. An actual provider overrun is recorded even if it exceeds the reservation/limit, flagged for operations, and blocks further admission that day; do not reject real billing data to preserve an artificial cap. This is an admission budget, not a provider-enforced absolute spend guarantee.
5. Insert state `reserved` with lease metadata empty, change the turn to `evaluating`, and commit. `UNIQUE(turn_id, attempt_no)` additionally prevents duplicate attempt creation. Do not reserve on an evaluated/cancelled turn or closed session.

### 6.3 Dispatch, crash recovery, and settlement

- A worker atomically claims `reserved -> dispatched`, sets a fresh `lease_token` and expiry, and commits **before** calling the provider. Compare-and-swap using the lease token fences stale workers. Pass the request UUID as provider idempotency key only if the provider contract supports it.
- Expired `reserved` work can be safely reclaimed or cancelled before dispatch. An expired `dispatched` lease becomes `unknown`, **not** immediately retried or released: the provider might have processed and billed it. A crash between dispatch marking and actual send is conservatively unknown. Reconcile using provider request ID/idempotency support; absent reliable reconciliation, retain the hold and stop automatic retry. Manual operational reconciliation is infrastructure maintenance, not an admin product feature.
- On a known provider result, lock the profile then session/turn/request, validate the active lease or authoritative reconciliation, and insert the single settlement log. Use the stable provider request ID with a uniqueness constraint where available. `succeeded` means a usable, validated evaluation proposal; known invalid-output/refusal/error results use `failed` but may still have nonzero usage/cost. Known nonbillable cancellation inserts a zero-cost log with source `confirmed_zero` and marks `cancelled`. `unknown` has no final usage log and retains its full reservation.
- Transition from an unresolved state to a terminal state and insert the log in the **same transaction**. A deferred constraint enforces exactly one log for `succeeded|failed|cancelled` and no log for `reserved|dispatched|unknown`. Terminal states cannot change. Repeated matching provider callbacks are idempotent; inconsistent callbacks are rejected for reconciliation, not silently overwritten.
- The reservation stops contributing to `held` when the terminal state commits, and the actual log then contributes to `charged`. Quota attribution remains on the original UTC reservation day even if settlement is next day. Provider `occurred_at` and settlement `created_at` retain both actual and processing time.
- The accepted learning result may be finalized in the settlement transaction or a subsequent short transaction. Persist validated proposed output in the request before marking success so a crash after billing settlement but before learning finalization is recoverable without another provider call. In the later transaction revalidate immutable context and claim the still-open turn. Charge every genuine physical attempt, but accept **one** learning result per turn.
- Explicitly terminal but late success for a cancelled turn remains charged; it is never attached as the accepted assessment. Deletion waits for unresolved calls to be settled or reconciled so a callback cannot recreate an erased student's records.

## 7. Referential integrity, deletion, and privacy

All FK updates use `ON UPDATE RESTRICT`. All FK deletes use **`ON DELETE RESTRICT`**, except `refresh_tokens.user_id -> users.id`, which uses `ON DELETE CASCADE`. No learning history or content is casually deleted by a cascade. Detailed composite consistency is in the dictionary; nullable context uses explicit all-or-none checks or a trigger rather than relying on `MATCH SIMPLE` null escape behavior.

### 7.1 Retention and erasure

- Published content/prompt/version rows and their identity keys are permanent. Archive catalog identities for visibility only. Referenced content is never replaced or repointed.
- Account closure immediately sets `users.disabled_at`, revokes refresh tokens, and blocks new work. Physical erasure is a controlled service procedure after outstanding provider attempts are reconciled. No web-facing admin feature is needed.
- Suggested initial retention, subject to product/legal approval: expired/revoked refresh tokens 30 days; optional raw redacted provider payloads 30 days; validated assessment proposals and active learning history while the account remains active. Financial retention and provider-side data deletion need an explicit legal policy before production. The schema does not claim that account closure removes data retained by an external provider.
- In a quiesced per-student erasure transaction, acquire the profile lock, ensure no unresolved requests, clear `assessment_turns.accepted_ai_request_id` only via the privileged erasure path, then delete in this order: review_attempts; review_schedules; mastery_evidence; student_concept_mastery; confidence_records; concept_evaluations; challenge_submissions; ai_usage_logs; ai_request_records (children before parents); student_responses; assessment_turns; assessment_sessions; refresh_tokens (rotation children before parents); student_profiles; users. The evaluated-turn aggregate and terminal-row immutability triggers recognize only this narrowly granted erasure procedure, not a client-settable bypass flag. All FKs remain enforced throughout. The turn's erased-in-transaction intermediate state is never visible outside the transaction; defer the aggregate consistency constraint until commit.
- If legally mandated per-account billing retention is later chosen, specify a separate approved anonymization/retention design before erasure; do not silently retain this schema's student-linked usage data after claiming erasure. Backups follow documented expiration and access policies; restore must reapply erasure records maintained by the deployment process.
- Store only password hashes (Argon2id encoded string) and refresh-token digests. No passwords, bearer tokens, AI API secrets, or prompt-injected credentials. Encrypt transport, database volumes, and backups. Provider payloads are redacted/allowlisted and optional; full submitted student text lives only where required. Free text must not be copied into logs by default.

## 8. Index and performance strategy

Use B-tree indexes for PKs, unique keys, FK lookups, timeline pagination, queue claims, quota aggregation, and due review queries. PostgreSQL does not automatically index referencing FK columns: the dictionary mandates an index for every FK tuple unless an existing index has that exact leading prefix. Avoid duplicate indexes for a unique constraint's existing index. Partial queue/due indexes target unresolved records; no JSONB GIN indexes until a measured query justifies them.

Read paths: public content key -> UUID -> pinned bundle; student sessions by start time; ordered turns by session/turn number; response -> complete concept evaluations; per-version mastery by student; due reviews by student/due time; usage by student/quota date. Use keyset pagination with timestamp plus UUID. No partitioning, denormalized analytics warehouse, vectors, or event-stream infrastructure is needed in Phase 0. UUID v4 insert locality is acceptable initially; any later UUID strategy change must preserve existing IDs.

## 9. Staged Alembic migration and rollback plan — specification only

**No migration files or executable DDL are created in Phase 0.** The following are future revision boundaries. Use explicit constraint names (`pk_*`, `fk_*`, `uq_*`, `ck_*`, `ix_*`), reviewed Alembic operations, and schema tests. Autogeneration cannot infer trigger semantics, RLS, canonicalization, or safe data backfills.

| Stage / future revision | Upgrade specification and acceptance gate | Downgrade / rollback specification |
|---|---|---|
| 0001 foundation | Verify PostgreSQL 16+, UTC connection setting, core `gen_random_uuid()`, least-privilege migration/runtime/worker/publication/erasure roles. No extension required for UUIDs; decide vetted SHA-256 computation dependency explicitly before implementation. Establish naming conventions, migration advisory lock, short lock timeout, and backup/restore rehearsal. | Remove only objects owned by this revision after all dependents are removed. Never drop shared roles/extensions or production databases as a downgrade side effect. |
| 0002 identities | Create users, refresh_tokens, student_profiles, subjects, topics, concepts; PK/unique/local checks and ownership FKs. Add refresh rotation consistency and archival/identity guards. Test case-normalized email uniqueness, one profile per user, token digest uniqueness, UUIDs, UTC and ownership denial. | Revoke writers; export necessary data; drop child tokens/profiles before users and catalog identities only after later content revisions are removed. Refuse populated destructive downgrade without an explicitly approved backup/export and data-loss acknowledgment. |
| 0003 curriculum bundles | Create content_versions then topic_concepts, concept_prerequisites, reference_explanations, misconceptions, question_bank, practical_challenges. Add subject/topic/version membership FKs, publication procedure and deferred validators, immutability and acyclicity checks. Exercise atomic publication and rejection of changed/extra children. No production seed data is assumed. | Drop publication entry point first; remove constraints/triggers and child tables in reverse dependency order, then content_versions. Published rows cannot be deleted during normal operation; destructive rollback requires maintenance mode and explicit data-loss approval. Preserve exported version IDs/hashes for any restore. |
| 0004 prompt and assessment skeleton | Create prompt_versions, assessment_sessions, assessment_turns, student_responses, challenge_submissions, confidence_records. Initially create accepted-request UUID column without its FK, with no runtime grants yet. Define question/challenge XOR, context uniques/FKs, response immutability and lifecycle checks. | Drop child confidence/submission/response rows/tables, then turns/sessions/prompts after AI constraints from later stages are removed. Never downgrade an active deployment into a schema that accepts unpinned assessments. |
| 0005 AI ledger | Create ai_request_records and ai_usage_logs, then add the turn accepted-request composite FK to close the dependency cycle. Install reservation/settlement guards, worker lease fencing, immutable pricing and terminal-state checks. Exercise two simultaneous admissions, duplicate keys, stale leases, unknown outcomes, and duplicate settlement. | Stop dispatch; reconcile all unresolved attempts; export billing history. Drop accepted-request FK first, then settlement constraints/log table and request table. An unknown provider outcome blocks destructive downgrade; schema rollback cannot undo external charges. |
| 0006 evaluation and mastery | Create concept_evaluations, student_concept_mastery, mastery_evidence, review_schedules, review_attempts; complete aggregate/finalization and mastery/review deferred checks. Add transactional finalization procedure. Test all labels, rounding thresholds, all-uncertain, wrong-student/version rejection, duplicate evidence, cancellation races, and review ordering. | Pause finalization; snapshot history. Drop review attempts/schedules, evidence/mastery and evaluations in reverse dependency order, then aggregate validators dependent on them. Preserve raw immutable responses/pins for controlled replay, but never promise replay produces the same AI output unless the persisted proposal is retained. |
| 0007 security and query readiness | Enable/FORCE RLS, install policies and restricted procedure grants, controlled erasure path, and all remaining lookup/partial indexes. Security tests impersonate two students and worker scopes; verify no direct score/content/usage mutation. Run full FK/immutability/erasure and query-plan checks. No runtime access until all gates pass. | Revoke runtime traffic first. Roll policies/procedures back to the prior secure release, not to unprotected access. Removing RLS while leaving runtime grants is forbidden. Drop only this revision's indexes, respecting concurrent-index transaction rules. |
| 0008 acceptance baseline | Run empty-database upgrade-to-head and restore/reupgrade rehearsals; publish test-only fixture bundles in isolated test databases; capture schema manifest and migration checksum. No seed credentials, production students, or live provider calls. Promote only after all invariants pass. | This is a validation gate, not a data-transforming revision unless future implementation explicitly records one. Roll back the application first when schema is backward compatible; prefer forward repairs for populated databases. |

### 9.1 Operational details

- Empty-database DDL can use ordinary transactional index creation. Later large-table indexes use `CREATE INDEX CONCURRENTLY` through Alembic's autocommit block, separate from table/constraint transactions; check invalid leftover indexes after interruption and retry safely. Its downgrade similarly uses concurrent drop where appropriate.
- Later schema changes use expand/backfill/validate/contract: nullable addition; dual-compatible application; bounded idempotent batches with checkpointing; FK/CHECK `NOT VALID` where PostgreSQL supports it; `VALIDATE CONSTRAINT`; confirm zero null/invalid rows; enforce NOT NULL; only later remove old fields. Unique constraints need their own duplicate audit and suitable unique index, not a nonexistent `UNIQUE NOT VALID` shortcut.
- Take a restorable snapshot and test point-in-time recovery before destructive work. Record migration start/end, schema revision, row counts, validation results, and rollback decision. Do not log student text or secrets.
- Backfills that change rubric interpretation must create a new version and new derived mastery scope; never rewrite historic labels to fit a new contract. Restore keeps original UUID/public-key mapping and all immutable pins.
- A downgrade must check for dependent data and fail safely rather than `CASCADE` away evidence. Destructive downgrades are allowed only for disposable test databases or after explicit approval plus a tested restore/export plan. “Rollback” never cancels a provider invoice or repairs a stale worker by itself.

### 9.2 Required future acceptance tests

1. All 26 tables have UUID PKs; every documented column/default/check/FK/index exists; no admin or assessments table appears.
2. Wrong student, session, turn, topic, concept, bundle/rubric, prompt, question/challenge, accepted request, and mastery links fail at the database boundary, including nullable-link cases.
3. Complete valid publication commits; cycles, cross-subject membership, orphan concepts, zero weights, changed hashes, and later mutation/child insertion fail.
4. Valid grading reproduces numeric examples and boundary outcomes; incomplete/duplicate/unknown concepts and malformed evidence are rejected; uncertainty fraction is weight-based.
5. Racing finalizations produce one accepted aggregate and one evidence row per evaluation; racing reservations cannot overspend admitted budget; retries and worker crashes never erase holds or double-charge a settlement.
6. A confirmed billed failure is logged without mastery; an unresolved timeout remains held; a late success for a cancelled turn is charged without learning effects.
7. Erasure, archival, token rotation/replay revocation, RLS isolation, and retention procedures work under concurrent activity.
8. Upgrade/rollback/reupgrade succeeds on a disposable database; populated destructive downgrade blocks by default; no live AI API is required for schema tests.

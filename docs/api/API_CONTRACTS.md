# API contracts — planned, not implemented

Base `/api/v1`; JSON UTF-8. UUID resource IDs, dot-separated stable content keys (e.g. `python.variables`). UTC ISO-8601 timestamps. Only assessment DTOs currently exist as Pydantic/TypeScript; endpoint DTOs below are specifications for Phase 1 onward.

## Common rules
All routes except register/login and cookie-based refresh require bearer access token. Logout accepts the refresh cookie even when access has expired. Every personal query filters authenticated user_id; inaccessible IDs return 404. No administrative routes. Server pins content/rubric/prompt versions; clients cannot assign grades, success, weights or provider provenance.

List envelope `{items: T[], next_cursor: string|null, has_more: boolean}`. Query `limit` 1..100 (default 20), opaque signed cursor binding user/filter/order; order `(created_at,id)` descending. `next_cursor=null` iff no next page. Return no totals unless explicitly requested and inexpensive.

Required `Idempotency-Key: UUID` on session create, response submission, speech requests, challenge submissions and review attempts. Scope `(user,route,key)`; canonical payload hash mismatch => 409 IDEMPOTENCY_CONFLICT; same hash returns same resource/operation without new charge. Finalization and logout naturally idempotent. Optimistic session revision prevents parallel turns; 409 TURN_CONFLICT.

Long-running hosted operations return **202**, `Location: /api/v1/operations/{operation_id}` and `{operation_id:UUID,status:'pending',poll_after_ms:1000}`. Poll uses bounded backoff. Operation record maps to logical `ai_request_records` root; child attempts preserve provider lineage. Leases/recovery are in database design; no in-memory-only reliability claim. `GET operations/{id}` => `{operation_id,status:pending|running|succeeded|failed|cancelled,result_url:string|null,error:Error|null}`. Terminal results are only visible after final DB commit.

## Endpoint matrix
All `{id}` resource parameters below are UUIDs unless named `_key`. Errors share `ERROR_CODES.md` envelope.

| Method / route | Request fields / constraints | Success | Important failure |
|---|---|---|---|
| POST `/auth/register` | email <=254 normalized, password 12..128 characters (do not trim), full_name 1..100 | 201 `{user_id,email,full_name,created_at}` | 409 EMAIL_ALREADY_EXISTS; 422 invalid input; rate limit |
| POST `/auth/login` | email,password | 200 `{access_token,token_type:'bearer',expires_in:1800}`; refresh cookie | 401 AUTH_INVALID_CREDENTIALS; generic message |
| POST `/auth/refresh` | refresh cookie, CSRF header; empty body | 200 token envelope + rotated cookie | 401 REFRESH_INVALID/REFRESH_REPLAY |
| POST `/auth/logout` | refresh cookie, CSRF header | 204; revoke family, clear cookie | no token disclosure |
| GET `/auth/me` | none | 200 `{user_id,email,full_name,timezone,preferred_mode,hosted_ai_consent,updated_at}` | 401 |
| PATCH `/auth/me` | optional full_name, valid IANA timezone, preferred_mode VOICE/TEXT/HYBRID, hosted_ai_consent bool; at least one | 200 profile | 422; consent withdrawal prevents new provider calls |
| GET `/knowledge/subjects` | pagination | 200 list `{subject_key,title}` | 401 |
| GET `/knowledge/topics` | subject_key, pagination | 200 list `{topic_key,title,content_version}` | 422 unknown key |
| GET `/knowledge/topics/{topic_key}` | none | 200 public topic/concepts/prerequisite keys and version | 404; omit private answers/challenge expected reasoning |
| POST `/sessions` | topic_id stable key; mode; self_confidence integer 0..100 or null | 201 `{session_id,topic_id,mode,status,content_version,rubric_version,prompt_version,revision,max_turns:8}` | 403 CONSENT_REQUIRED; 422 unknown topic |
| GET `/sessions` | status/topic filters, pagination | 200 own history list | 401 |
| GET `/sessions/{id}` | none | 200 session + ordered turn IDs + persisted revision | 404 |
| POST `/sessions/{id}/turns` | expected_revision integer; optional target IDs are NOT accepted | 202 operation for initial/next adaptive question | 409 pending turn; 409 SESSION_CLOSED; 429 budget |
| POST `/sessions/{id}/turns/{turn_id}/responses` | expected_revision; transcript_text 1..12000 chars; source TEXT/AUDIO; transcription_operation_id UUID required for AUDIO; self_confidence 0..100|null | 202 assessment operation; stable response_id retrievable from session | 409 turn/revision; 422 EMPTY_TRANSCRIPT; 403 consent |
| POST `/sessions/{id}/finalize` | reason student_finished/max_turns; expected_revision | 200 `{session_id,status:'completed',summary:SessionSummary}` from final existing evidence | 409 if operation pending; no extra LLM grade |
| GET `/assessments` | session/topic filters,pagination | 200 list `{assessment_id,session_id,topic_id,coverage_score,accuracy_score,created_at}` | 404 inaccessible filter |
| GET `/assessments/{id}` | none | 200 **AssessmentResult** exact strict contract | 404 |
| GET `/operations/{id}` | none | 200 operation envelope above | 404 |
| POST `/speech/transcribe` | multipart audio + session_id,turn_id,expected_revision; <=10 MiB and decoded <=180s | 202 operation; terminal result_url exposes `{transcript,duration_seconds,language,transcription_operation_id}` | 413 AUDIO_TOO_LARGE,422 AUDIO_INVALID,415 AUDIO_UNSUPPORTED |
| POST `/speech/synthesize` | session_id,turn_id (server loads its own question text, not arbitrary client billing text) | 202 operation; terminal owner-only short-lived audio response | 429 quota; configured/browser fallback |
| GET `/graph/concept-map` | topic_key | 200 `{nodes:[{concept_id,state,assessed_at}],edges:[{prerequisite_id,concept_id}],content_version}` | unassessed nodes explicitly unknown |
| GET `/challenges` | topic_key,pagination | 200 list `{challenge_id,prompt,target_concept_ids}` | never reveal expected reasoning |
| POST `/challenges/{id}/submissions` | solution_text 1..12000; session_id optional; self_confidence 0..100|null | 202 operation; result `{submission_id,reasoning_score:number|null,application_score:number|null,evaluated_steps,feedback}` | 422; server scores step rubric |
| GET `/review/queue` | due_before UTC,pagination | 200 list `{schedule_id,concept_id,due_at,prompt}` | only current student |
| POST `/review/{schedule_id}/attempts` | explanation_text 1..12000; self_confidence 0..100|null | 202 operation; result `{attempt_id,assessment_id,next_due_at,retention_score:number|null}` | 409 stale schedule; NO client success field |
| GET `/analytics/summary` | from/to dates bounded 366 days | 200 `{dimensions,assessed_counts,series}`; missing dimensions null | never equate missing to zero |
| GET `/usage/quota` | none | 200 `{requests_used,requests_reserved,daily_limit,estimated_monthly_usd,budget_usd,reset_at}` | nullable unknown financial usage |

## AssessmentResult wire definition
Exact fields: schema_version `'1.0.0'`; assessment_id/session_id/response_id UUID; topic_id; rubric_version; concept_evaluations[]; coverage_score/accuracy_score float|null (0..100); uncertainty_weight float (0..1); recommended_followup_concept_ids[]; provider; model; prompt_version; processing_time_ms integer >=0. Each concept: concept_id, label, evidence_quote|null, explanation, misconception_ids[], requires_verification. See `backend/app/schemas/assessment.py` and `docs/ai/STRUCTURED_OUTPUTS.md` for contextual rejection rules.

SessionSummary includes latest final evaluation per required concept, assessed/required counts, independent dimensions `{conceptual_accuracy,concept_coverage,reasoning_ability,practical_application,knowledge_retention}` each float|null, and unassessed reasons. Session summary is NOT a second provider-generated numerical grade.

## Submission semantics and version safety
Audio transcription never automatically creates a scored response. Approval or explicitly opted-in review skipping submits the frozen transcript revision through the response endpoint; re-recording replaces only an unsubmitted draft. A duplicate submission returns the same response/operation. Student edits are retained as approved revision with provenance (original transcript privacy restricted), not overwritten after grading. A response must match session, turn, topic and pinned content. Server validates terminal result context before any mastery update.

## Security/error behavior
422 schema/context invalid, 401 auth invalid, 403 consent/CSRF, 404 not found/not owned, 409 revision/idempotency/state conflict, 413 bytes, 415 media, 429 quota, 502 malformed provider result, 503 provider unavailable/configuration incomplete, 504 deadline. Provider raw errors, prompts, API keys, hashes and private audio paths never appear in responses. Auth endpoints rate-limited independently from paid AI quotas. CORS alone is not CSRF protection.

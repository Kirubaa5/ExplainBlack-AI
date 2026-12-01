import uuid
from datetime import datetime, timezone
from sqlalchemy import UUID, Boolean, Float, ForeignKey, Integer, String, Text, DateTime, UniqueConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base, TimestampMixin


class User(Base, TimestampMixin):
    __tablename__ = "users"

    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    full_name: Mapped[str] = mapped_column(String(100), nullable=False)

    profile: Mapped["StudentProfile"] = relationship("StudentProfile", back_populates="user", uselist=False, cascade="all, delete-orphan")
    refresh_tokens: Mapped[list["RefreshToken"]] = relationship("RefreshToken", back_populates="user", cascade="all, delete-orphan")
    sessions: Mapped[list["AssessmentSession"]] = relationship("AssessmentSession", back_populates="user", cascade="all, delete-orphan")


class RefreshToken(Base, TimestampMixin):
    __tablename__ = "refresh_tokens"

    token_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    token_hash: Mapped[str] = mapped_column(String(64), unique=True, index=True, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    revoked: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    user: Mapped["User"] = relationship("User", back_populates="refresh_tokens")


class StudentProfile(Base, TimestampMixin):
    __tablename__ = "student_profiles"

    profile_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"), unique=True, nullable=False)
    timezone: Mapped[str] = mapped_column(String(50), default="Asia/Kolkata", nullable=False)
    preferred_mode: Mapped[str] = mapped_column(String(20), default="HYBRID", nullable=False)
    hosted_ai_consent: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    user: Mapped["User"] = relationship("User", back_populates="profile")


class Subject(Base, TimestampMixin):
    __tablename__ = "subjects"

    subject_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    subject_key: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)

    topics: Mapped[list["Topic"]] = relationship("Topic", back_populates="subject", cascade="all, delete-orphan")


class Topic(Base, TimestampMixin):
    __tablename__ = "topics"

    topic_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    topic_key: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    subject_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("subjects.subject_id", ondelete="CASCADE"), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    rubric_version: Mapped[str] = mapped_column(String(50), nullable=False)

    subject: Mapped["Subject"] = relationship("Subject", back_populates="topics")
    concepts: Mapped[list["Concept"]] = relationship("Concept", back_populates="topic", cascade="all, delete-orphan")


class Concept(Base, TimestampMixin):
    __tablename__ = "concepts"

    concept_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    concept_key: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    topic_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("topics.topic_id", ondelete="CASCADE"), nullable=False)
    definition: Mapped[str] = mapped_column(Text, nullable=False)
    weight: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    is_required: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    topic: Mapped["Topic"] = relationship("Topic", back_populates="concepts")
    references: Mapped[list["ReferenceExplanation"]] = relationship("ReferenceExplanation", back_populates="concept", cascade="all, delete-orphan")
    misconceptions: Mapped[list["Misconception"]] = relationship("Misconception", back_populates="concept", cascade="all, delete-orphan")


class TopicConcept(Base, TimestampMixin):
    __tablename__ = "topic_concepts"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    topic_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("topics.topic_id", ondelete="CASCADE"), nullable=False)
    concept_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("concepts.concept_id", ondelete="CASCADE"), nullable=False)

    __table_args__ = (UniqueConstraint("topic_id", "concept_id", name="uq_topic_concept"),)


class ConceptPrerequisite(Base, TimestampMixin):
    __tablename__ = "concept_prerequisites"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    concept_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("concepts.concept_id", ondelete="CASCADE"), nullable=False)
    prerequisite_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("concepts.concept_id", ondelete="CASCADE"), nullable=False)

    __table_args__ = (UniqueConstraint("concept_id", "prerequisite_id", name="uq_concept_prerequisite"),)


class ReferenceExplanation(Base, TimestampMixin):
    __tablename__ = "reference_explanations"

    reference_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    concept_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("concepts.concept_id", ondelete="CASCADE"), nullable=False)
    explanation_text: Mapped[str] = mapped_column(Text, nullable=False)

    concept: Mapped["Concept"] = relationship("Concept", back_populates="references")


class Misconception(Base, TimestampMixin):
    __tablename__ = "misconceptions"

    misconception_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    misconception_key: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    concept_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("concepts.concept_id", ondelete="CASCADE"), nullable=False)
    example_text: Mapped[str] = mapped_column(Text, nullable=False)
    correction_text: Mapped[str] = mapped_column(Text, nullable=False)

    concept: Mapped["Concept"] = relationship("Concept", back_populates="misconceptions")


class QuestionBank(Base, TimestampMixin):
    __tablename__ = "question_bank"

    question_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    question_key: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    topic_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("topics.topic_id", ondelete="CASCADE"), nullable=False)
    kind: Mapped[str] = mapped_column(String(50), nullable=False)
    prompt_text: Mapped[str] = mapped_column(Text, nullable=False)


class PracticalChallenge(Base, TimestampMixin):
    __tablename__ = "practical_challenges"

    challenge_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    challenge_key: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    topic_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("topics.topic_id", ondelete="CASCADE"), nullable=False)
    prompt_text: Mapped[str] = mapped_column(Text, nullable=False)
    expected_reasoning: Mapped[str] = mapped_column(Text, nullable=False)


class ContentVersion(Base, TimestampMixin):
    __tablename__ = "content_versions"

    version_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    version_string: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    content_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="reviewed", nullable=False)


class PromptVersion(Base, TimestampMixin):
    __tablename__ = "prompt_versions"

    prompt_version_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    prompt_key: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    version_string: Mapped[str] = mapped_column(String(50), nullable=False)
    template_text: Mapped[str] = mapped_column(Text, nullable=False)
    template_hash: Mapped[str] = mapped_column(String(64), nullable=False)

    __table_args__ = (UniqueConstraint("prompt_key", "version_string", name="uq_prompt_version"),)


class AssessmentSession(Base, TimestampMixin):
    __tablename__ = "assessment_sessions"

    session_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False, index=True)
    topic_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("topics.topic_id", ondelete="CASCADE"), nullable=False)
    content_version_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("content_versions.version_id"), nullable=True)
    prompt_version_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("prompt_versions.prompt_version_id"), nullable=True)
    mode: Mapped[str] = mapped_column(String(20), default="TEXT", nullable=False)
    status: Mapped[str] = mapped_column(String(30), default="ACTIVE", nullable=False)
    turn_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    maximum_turns: Mapped[int] = mapped_column(Integer, default=8, nullable=False)
    revision: Mapped[int] = mapped_column(Integer, default=1, nullable=False)

    user: Mapped["User"] = relationship("User", back_populates="sessions")
    turns: Mapped[list["AssessmentTurn"]] = relationship("AssessmentTurn", back_populates="session", cascade="all, delete-orphan")


class AssessmentTurn(Base, TimestampMixin):
    __tablename__ = "assessment_turns"

    turn_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("assessment_sessions.session_id", ondelete="CASCADE"), nullable=False, index=True)
    sequence_number: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    role: Mapped[str] = mapped_column(String(20), nullable=False)
    question_text: Mapped[str] = mapped_column(Text, nullable=False)
    message_text: Mapped[str] = mapped_column(Text, nullable=False)
    modality: Mapped[str] = mapped_column(String(20), default="TEXT", nullable=False)
    idempotency_key: Mapped[str | None] = mapped_column(String(64), nullable=True, index=True)
    processing_status: Mapped[str] = mapped_column(String(30), default="COMPLETED", nullable=False)
    turn_index: Mapped[int] = mapped_column(Integer, nullable=False)

    session: Mapped["AssessmentSession"] = relationship("AssessmentSession", back_populates="turns")
    responses: Mapped[list["StudentResponse"]] = relationship("StudentResponse", back_populates="turn", cascade="all, delete-orphan")


class StudentResponse(Base, TimestampMixin):
    __tablename__ = "student_responses"

    response_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    turn_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("assessment_turns.turn_id", ondelete="CASCADE"), nullable=False)
    transcript_text: Mapped[str] = mapped_column(Text, nullable=False)
    source_mode: Mapped[str] = mapped_column(String(20), default="TEXT", nullable=False)

    turn: Mapped["AssessmentTurn"] = relationship("AssessmentTurn", back_populates="responses")
    evaluations: Mapped[list["ConceptEvaluation"]] = relationship("ConceptEvaluation", back_populates="response", cascade="all, delete-orphan")


class ConceptEvaluation(Base, TimestampMixin):
    __tablename__ = "concept_evaluations"

    evaluation_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    response_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("student_responses.response_id", ondelete="CASCADE"), nullable=False, index=True)
    concept_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("concepts.concept_id", ondelete="CASCADE"), nullable=False)
    label: Mapped[str] = mapped_column(String(30), nullable=False)
    evidence_quote: Mapped[str | None] = mapped_column(Text, nullable=True)
    explanation: Mapped[str] = mapped_column(Text, nullable=False)
    requires_verification: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    response: Mapped["StudentResponse"] = relationship("StudentResponse", back_populates="evaluations")


class ConfidenceRecord(Base, TimestampMixin):
    __tablename__ = "confidence_records"

    confidence_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    session_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("assessment_sessions.session_id", ondelete="CASCADE"), nullable=False)
    confidence_score: Mapped[int] = mapped_column(Integer, nullable=False)


class StudentConceptMastery(Base, TimestampMixin):
    __tablename__ = "student_concept_mastery"

    mastery_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False, index=True)
    concept_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("concepts.concept_id", ondelete="CASCADE"), nullable=False)
    mastery_state: Mapped[str] = mapped_column(String(30), default="unassessed", nullable=False)
    coverage_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    accuracy_score: Mapped[float | None] = mapped_column(Float, nullable=True)


class MasteryEvidence(Base, TimestampMixin):
    __tablename__ = "mastery_evidence"

    evidence_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    mastery_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("student_concept_mastery.mastery_id", ondelete="CASCADE"), nullable=False)
    evaluation_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("concept_evaluations.evaluation_id", ondelete="CASCADE"), nullable=False)


class ChallengeSubmission(Base, TimestampMixin):
    __tablename__ = "challenge_submissions"

    submission_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False, index=True)
    challenge_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("practical_challenges.challenge_id", ondelete="CASCADE"), nullable=False)
    solution_text: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(String(30), default="evaluated", nullable=False)
    feedback: Mapped[str] = mapped_column(Text, nullable=False)


class ReviewSchedule(Base, TimestampMixin):
    __tablename__ = "review_schedules"

    schedule_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False, index=True)
    concept_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("concepts.concept_id", ondelete="CASCADE"), nullable=False)
    due_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    interval_days: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)


class ReviewAttempt(Base, TimestampMixin):
    __tablename__ = "review_attempts"

    attempt_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    schedule_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("review_schedules.schedule_id", ondelete="CASCADE"), nullable=False)
    success: Mapped[bool] = mapped_column(Boolean, nullable=False)
    confidence_rating: Mapped[int] = mapped_column(Integer, nullable=False)


class AIRequestRecord(Base, TimestampMixin):
    __tablename__ = "ai_request_records"

    request_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    operation_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), index=True, nullable=False)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True, index=True)
    provider: Mapped[str] = mapped_column(String(50), nullable=False)
    model: Mapped[str] = mapped_column(String(100), nullable=False)
    task_type: Mapped[str] = mapped_column(String(50), nullable=False)
    attempt_number: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False)
    latency_ms: Mapped[int] = mapped_column(Integer, nullable=False)


class AIUsageLog(Base, TimestampMixin):
    __tablename__ = "ai_usage_logs"

    usage_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    request_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("ai_request_records.request_id", ondelete="CASCADE"), nullable=False)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False, index=True)
    input_tokens: Mapped[int | None] = mapped_column(Integer, nullable=True)
    output_tokens: Mapped[int | None] = mapped_column(Integer, nullable=True)
    audio_seconds: Mapped[float | None] = mapped_column(Float, nullable=True)
    estimated_cost_usd: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)

    __table_args__ = (Index("idx_ai_usage_user_timestamp", "user_id", "created_at"),)

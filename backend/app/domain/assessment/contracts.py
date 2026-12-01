from typing import Literal, Optional
from pydantic import BaseModel, Field
import uuid

ConceptLabel = Literal["DEMONSTRATED", "CONTRADICTED", "NOT_DEMONSTRATED", "UNCERTAIN"]

class AssessmentEvaluateRequest(BaseModel):
    student_id: uuid.UUID
    topic_id: uuid.UUID
    session_id: uuid.UUID
    response_text: str = Field(..., min_length=1)
    response_modality: Literal["TEXT", "VOICE"] = "TEXT"
    question_id: Optional[uuid.UUID] = None
    targeted_concept_ids: list[str] = Field(..., min_items=1)
    rubric_version: str = "1.0.0"

class ConceptEvaluationResult(BaseModel):
    concept_id: str
    label: ConceptLabel
    evidence_quote: Optional[str] = None
    explanation: str
    requires_verification: bool = False
    evidence_valid: Optional[bool] = None

class AssessmentEvaluateResponse(BaseModel):
    assessment_id: uuid.UUID
    session_id: uuid.UUID
    evaluations: list[ConceptEvaluationResult]
    coverage_score: Optional[float] = None
    accuracy_score: Optional[float] = None
    verification_triggered: bool = False
    primary_provider: str
    secondary_provider: Optional[str] = None
    feedback_text: str

"""Phase 0 executable contracts, NOT a running assessment service.

JSON inputs use model_validate_json(..., context=...). Trusted application
assembly MUST supply transcript, target_concept_ids, misconception_ids and weights.
Provider DTOs intentionally cannot set scores or authoritative metadata.
"""
from math import isclose
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, ValidationInfo, model_validator

Label = Literal["demonstrated", "contradicted", "not_demonstrated", "uncertain"]


class StrictContract(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, allow_inf_nan=False)


class ConceptEvaluation(StrictContract):
    concept_id: str = Field(min_length=1)
    label: Label
    evidence_quote: str | None
    explanation: str = Field(min_length=1, max_length=4000)
    misconception_ids: list[str]
    requires_verification: bool

    @model_validator(mode="after")
    def evidence_shape(self) -> "ConceptEvaluation":
        if self.label in {"demonstrated", "contradicted"} and (
            self.evidence_quote is None or not self.evidence_quote.strip()
        ):
            raise ValueError("demonstrated/contradicted require nonblank evidence")
        if len(set(self.misconception_ids)) != len(self.misconception_ids):
            raise ValueError("duplicate misconception identifiers")
        if self.label != "contradicted" and self.misconception_ids:
            raise ValueError("misconceptions require an explicit contradiction")
        return self


class ProviderAssessment(StrictContract):
    """The only assessment payload an LLM may author."""
    concept_evaluations: list[ConceptEvaluation] = Field(min_length=1)


class AssessmentResult(StrictContract):
    schema_version: Literal["1.0.0"]
    assessment_id: UUID
    session_id: UUID
    response_id: UUID
    topic_id: str = Field(min_length=1)
    rubric_version: str = Field(min_length=1)
    concept_evaluations: list[ConceptEvaluation] = Field(min_length=1)
    coverage_score: float | None = Field(ge=0, le=100)
    accuracy_score: float | None = Field(ge=0, le=100)
    uncertainty_weight: float = Field(ge=0, le=1)
    recommended_followup_concept_ids: list[str]
    provider: str = Field(min_length=1)
    model: str = Field(min_length=1)
    prompt_version: str = Field(min_length=1)
    processing_time_ms: int = Field(ge=0)

    @model_validator(mode="after")
    def verify_against_trusted_context(self, info: ValidationInfo) -> "AssessmentResult":
        ctx = info.context or {}
        required = {"transcript", "target_concept_ids", "misconception_ids", "weights"}
        if not required.issubset(ctx):
            raise ValueError("trusted assessment validation context required")
        targets = set(ctx["target_concept_ids"])
        ids = [item.concept_id for item in self.concept_evaluations]
        if len(ids) != len(set(ids)) or set(ids) != targets:
            raise ValueError("exactly one evaluation per targeted concept required")
        weights = ctx["weights"]
        # Weights cover the FULL required topic rubric, not just selected targets.
        if not targets.issubset(weights) or any(
            isinstance(w, bool) or not isinstance(w, (float, int)) or not 0 < w < float("inf")
            for w in weights.values()
        ):
            raise ValueError("invalid required rubric weights")
        for item in self.concept_evaluations:
            if item.evidence_quote is not None and (
                not item.evidence_quote.strip() or item.evidence_quote not in ctx["transcript"]
            ):
                raise ValueError("evidence must be a literal nonblank transcript substring")
            allowed = set(ctx["misconception_ids"].get(item.concept_id, []))
            if not set(item.misconception_ids).issubset(allowed):
                raise ValueError("unknown or cross-concept misconception")
        follows = self.recommended_followup_concept_ids
        if len(follows) != len(set(follows)) or not set(follows).issubset(weights):
            raise ValueError("unknown or duplicate follow-up concept")
        total = sum(weights.values())
        correct = sum(weights[e.concept_id] for e in self.concept_evaluations if e.label == "demonstrated")
        wrong = sum(weights[e.concept_id] for e in self.concept_evaluations if e.label == "contradicted")
        uncertain = sum(weights[e.concept_id] for e in self.concept_evaluations if e.label == "uncertain")
        expected = (100 * correct / total if total else None,
                    100 * correct / (correct + wrong) if correct + wrong else None,
                    uncertain / total if total else 0.0)
        for actual, calculated in zip(
            (self.coverage_score, self.accuracy_score, self.uncertainty_weight), expected
        ):
            if (actual is None) != (calculated is None) or (
                actual is not None and not isclose(actual, calculated, rel_tol=1e-9, abs_tol=1e-7)
            ):
                raise ValueError("scores must match deterministic rubric calculation")
        return self

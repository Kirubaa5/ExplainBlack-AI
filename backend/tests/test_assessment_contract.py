"""Contract-only fixtures are synthetic; no provider calls or student data."""
import json
from uuid import uuid4

import pytest
from pydantic import ValidationError

from app.schemas.assessment import AssessmentResult, ProviderAssessment


def fixture():
    payload = {
        "schema_version": "1.0.0", "assessment_id": str(uuid4()),
        "session_id": str(uuid4()), "response_id": str(uuid4()),
        "topic_id": "python.variables", "rubric_version": "1.0.0",
        "concept_evaluations": [{"concept_id": "python.binding", "label": "demonstrated",
            "evidence_quote": "Names refer to objects.", "explanation": "Explicit binding statement.",
            "misconception_ids": [], "requires_verification": False}],
        "coverage_score": 25.0, "accuracy_score": 100.0, "uncertainty_weight": 0.0,
        "recommended_followup_concept_ids": ["python.mutability"],
        "provider": "fixture", "model": "synthetic", "prompt_version": "1.0.0",
        "processing_time_ms": 0,
    }
    ctx = {"transcript": "Names refer to objects.", "target_concept_ids": ["python.binding"],
           "weights": {"python.binding": 1.0, "python.mutability": 3.0}, "misconception_ids": {}}
    return payload, ctx


def validate(payload, ctx):
    return AssessmentResult.model_validate_json(json.dumps(payload), context=ctx)


def test_high_accuracy_is_not_complete_coverage():
    payload, ctx = fixture()
    result = validate(payload, ctx)
    assert result.coverage_score == 25 and result.accuracy_score == 100


@pytest.mark.parametrize("label,uncertainty", [("not_demonstrated", 0.0), ("uncertain", 0.25)])
def test_no_correct_or_wrong_evidence_has_null_accuracy(label, uncertainty):
    payload, ctx = fixture()
    payload["concept_evaluations"][0].update(label=label, evidence_quote=None)
    payload.update(coverage_score=0.0, accuracy_score=None, uncertainty_weight=uncertainty)
    assert validate(payload, ctx).accuracy_score is None


@pytest.mark.parametrize("field,value", [
    ("concept_id", "unknown"), ("evidence_quote", "invented quote"),
    ("evidence_quote", None), ("misconception_ids", ["unknown"]),
    ("requires_verification", "false"), ("label", "correct"),
])
def test_bad_evaluation_is_rejected(field, value):
    payload, ctx = fixture()
    payload["concept_evaluations"][0][field] = value
    with pytest.raises(ValidationError):
        validate(payload, ctx)


@pytest.mark.parametrize("change", ["duplicate", "missing", "score", "extra", "context", "followup", "weight"])
def test_context_invariants(change):
    payload, ctx = fixture()
    if change == "duplicate": payload["concept_evaluations"] *= 2
    if change == "missing": ctx["target_concept_ids"].append("python.mutability")
    if change == "score": payload["coverage_score"] = 100.0
    if change == "extra": payload["grade"] = "A"
    if change == "context": ctx = {}
    if change == "followup": payload["recommended_followup_concept_ids"] = ["unknown"]
    if change == "weight": ctx["weights"]["python.binding"] = float("inf")
    with pytest.raises(ValidationError):
        validate(payload, ctx)


def test_provider_cannot_assign_scores():
    payload, _ = fixture()
    with pytest.raises(ValidationError):
        ProviderAssessment.model_validate({"concept_evaluations": [], "coverage_score": 100.0})


def test_contradiction_is_not_missing():
    payload, ctx = fixture()
    payload["concept_evaluations"][0].update(label="contradicted", misconception_ids=["python.copy"])
    ctx["misconception_ids"] = {"python.binding": ["python.copy"]}
    payload.update(coverage_score=0.0, accuracy_score=0.0)
    assert validate(payload, ctx).accuracy_score == 0

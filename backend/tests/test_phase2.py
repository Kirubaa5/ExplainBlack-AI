import pytest
from app.domain.assessment.scoring import calculate_scores
from app.domain.assessment.evidence_validator import validate_evidence
from app.domain.assessment.verification_policy import VerificationPolicy
from ml.baselines.sklearn_baseline import SklearnClassifierBaseline

def test_scoring_formulas():
    evaluations = [
        {"concept_id": "c1", "label": "DEMONSTRATED"},
        {"concept_id": "c2", "label": "CONTRADICTED"},
        {"concept_id": "c3", "label": "NOT_DEMONSTRATED"}
    ]
    concept_weights = {"c1": 2.0, "c2": 1.0, "c3": 1.0}
    required_concept_ids = ["c1", "c2", "c3"]

    coverage, accuracy = calculate_scores(evaluations, concept_weights, required_concept_ids)
    # demonstrated weight = 2.0, required weight = 4.0 -> coverage = 50.0%
    # accuracy = 100 * 2.0 / (2.0 + 1.0) = 66.67%
    assert coverage == 50.0
    assert accuracy == 66.67

def test_evidence_validator():
    response = "Assignment in Python binds a name to an object."
    valid, _, _ = validate_evidence(response, "binds a name to an object", "DEMONSTRATED")
    assert valid is True

    invalid, _, _ = validate_evidence(response, "completely fabricated quote", "DEMONSTRATED")
    assert invalid is False

def test_verification_policy():
    evals_normal = [{"concept_id": "c1", "label": "DEMONSTRATED"}]
    assert VerificationPolicy.should_verify(evals_normal) is False

    evals_uncertain = [{"concept_id": "c1", "label": "UNCERTAIN"}]
    assert VerificationPolicy.should_verify(evals_uncertain) is True

def test_sklearn_baseline_prediction():
    baseline = SklearnClassifierBaseline()
    pred = baseline.predict("A Python assignment binds a name to an object.", "Assignment binds names to objects.")
    assert pred in ("DEMONSTRATED", "CONTRADICTED", "NOT_DEMONSTRATED", "UNCERTAIN")

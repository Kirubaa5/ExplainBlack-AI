import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.domain.intelligence.confidence_service import ConfidenceCalibrationService
from app.domain.intelligence.knowledge_graph_service import KnowledgeGraphService
from app.domain.intelligence.review_service import ReviewSchedulerService

client = TestClient(app)

def test_confidence_calibration_service():
    res1 = ConfidenceCalibrationService.evaluate_calibration(90.0, 70.0)
    assert res1["calibration_status"] == "OVERESTIMATED"
    assert res1["calibration_gap"] == 20.0

    res2 = ConfidenceCalibrationService.evaluate_calibration(50.0, 80.0)
    assert res2["calibration_status"] == "UNDERESTIMATED"
    assert res2["calibration_gap"] == -30.0

    res3 = ConfidenceCalibrationService.evaluate_calibration(75.0, 72.0)
    assert res3["calibration_status"] == "ALIGNED"
    assert res3["calibration_gap"] == 3.0

def test_knowledge_graph_service():
    concepts = [{"concept_id": "c1"}, {"concept_id": "c2"}, {"concept_id": "c3"}]
    prereqs = [{"prerequisite_id": "c1", "concept_id": "c2"}, {"prerequisite_id": "c2", "concept_id": "c3"}]
    graph_svc = KnowledgeGraphService(concepts, prereqs)
    assert graph_svc.validate_graph() is True
    topo = graph_svc.get_topological_order()
    assert topo == ["c1", "c2", "c3"]

def test_review_scheduler_service():
    # INTERVALS = [1, 3, 7, 14, 30]
    next_idx = ReviewSchedulerService.calculate_next_interval(1, 85.0) # score >= 80 -> index increments
    assert next_idx == 2

    next_idx_low = ReviewSchedulerService.calculate_next_interval(2, 40.0) # score < 50 -> index 0
    assert next_idx_low == 0

def test_phase4_api_endpoints():
    res_dash = client.get("/dashboard")
    assert res_dash.status_code == 200
    assert "overall_mastery" in res_dash.json()

    res_conf = client.get("/confidence/summary")
    assert res_conf.status_code == 200
    assert "overall_status" in res_conf.json()

    res_know = client.get("/knowledge/profile")
    assert res_know.status_code == 200

    res_chal = client.get("/challenges/recommended")
    assert res_chal.status_code == 200

    res_rev = client.get("/reviews/retention")
    assert res_rev.status_code == 200

    res_anal = client.get("/analytics/mastery")
    assert res_anal.status_code == 200
    assert "aggregate_score" in res_anal.json()

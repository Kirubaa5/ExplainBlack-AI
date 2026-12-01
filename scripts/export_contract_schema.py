"""Print JSON schemas to stdout; no generated file is silently overwritten."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
from app.schemas.assessment import AssessmentResult, ProviderAssessment  # noqa: E402

print(json.dumps({"assessment_result": AssessmentResult.model_json_schema(),
                  "provider_assessment": ProviderAssessment.model_json_schema()}, indent=2))

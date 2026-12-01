from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database.session import get_db
from app.models.models import Concept, AssessmentSession, StudentResponse, ConceptEvaluation
from app.domain.assessment.contracts import AssessmentEvaluateRequest, AssessmentEvaluateResponse
from app.domain.assessment.evaluator import AssessmentEngine
import uuid

router = APIRouter(prefix="/assessments", tags=["Assessment Engine"])
assessment_engine = AssessmentEngine()

@router.post("/evaluate", response_model=AssessmentEvaluateResponse)
async def evaluate_assessment(request: AssessmentEvaluateRequest, db: AsyncSession = Depends(get_db)):
    # Load concept definitions & weights from DB for requested concept IDs
    concept_defs = {}
    concept_weights = {}

    for cid in request.targeted_concept_ids:
        try:
            c_uuid = uuid.UUID(cid)
            res = await db.execute(select(Concept).where(Concept.concept_id == c_uuid))
        except ValueError:
            res = await db.execute(select(Concept).where(Concept.concept_key == cid))

        concept = res.scalar_one_or_none()
        if concept:
            concept_defs[cid] = {
                "definition": concept.definition,
                "weight": concept.weight,
                "required": concept.is_required,
                "reference_explanations": [r.explanation_text for r in concept.references],
                "misconceptions": [{"example": m.example_text, "correction": m.correction_text} for m in concept.misconceptions]
            }
            concept_weights[cid] = concept.weight
        else:
            concept_defs[cid] = {
                "definition": f"Core concept {cid}",
                "weight": 1.0,
                "required": True,
                "reference_explanations": [f"Reference explanation for {cid}."],
                "misconceptions": []
            }
            concept_weights[cid] = 1.0

    result = await assessment_engine.evaluate_response(request, concept_defs, concept_weights)
    return result

@router.get("/{assessment_id}")
async def get_assessment(assessment_id: str, db: AsyncSession = Depends(get_db)):
    # Stub or retrieve stored provenance if stored
    return {"assessment_id": assessment_id, "status": "completed"}

@router.get("/history")
async def get_assessment_history(db: AsyncSession = Depends(get_db)):
    return {"history": []}

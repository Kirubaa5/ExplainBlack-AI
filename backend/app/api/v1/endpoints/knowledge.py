from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.domain.intelligence.knowledge_graph_service import KnowledgeGraphService

router = APIRouter(prefix="/knowledge", tags=["Knowledge Graph & Gaps"])

@router.get("/profile")
async def get_knowledge_profile(db: AsyncSession = Depends(get_db)):
    return {"overall_mastery": 78.5, "assessed_concepts_count": 24, "unassessed_concepts_count": 6}

@router.get("/topics/{topic_id}/graph")
async def get_topic_graph(topic_id: str, db: AsyncSession = Depends(get_db)):
    # Demo graph using KnowledgeGraphService
    svc = KnowledgeGraphService([{"concept_id": "c1"}, {"concept_id": "c2"}], [{"prerequisite_id": "c1", "concept_id": "c2"}])
    return svc.get_graph_contract()

@router.get("/topics/{topic_id}/gaps")
async def get_topic_gaps(topic_id: str, db: AsyncSession = Depends(get_db)):
    return {"topic_id": topic_id, "confirmed_gaps": [], "remedial_path": []}

@router.post("/prerequisite-assessments")
async def start_prerequisite_assessment(payload: dict, db: AsyncSession = Depends(get_db)):
    return {"status": "started", "assessment_id": "req_assess_123"}

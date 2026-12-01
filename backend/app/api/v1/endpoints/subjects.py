from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database.session import get_db
from app.models.models import Subject, Topic, Concept, ReferenceExplanation, Misconception, QuestionBank, PracticalChallenge
import uuid

router = APIRouter(prefix="", tags=["Knowledge Base"])

@router.get("/subjects")
async def list_subjects(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Subject))
    subjects = result.scalars().all()
    return [
        {
            "subject_id": str(s.subject_id),
            "subject_key": s.subject_key,
            "title": s.title
        }
        for s in subjects
    ]

@router.get("/subjects/{subject_id}/topics")
async def list_topics_for_subject(subject_id: str, db: AsyncSession = Depends(get_db)):
    try:
        subj_uuid = uuid.UUID(subject_id)
        res = await db.execute(select(Topic).where(Topic.subject_id == subj_uuid))
    except ValueError:
        res = await db.execute(select(Topic).join(Subject).where(Subject.subject_key == subject_id))

    topics = res.scalars().all()
    return [
        {
            "topic_id": str(t.topic_id),
            "topic_key": t.topic_key,
            "title": t.title,
            "rubric_version": t.rubric_version
        }
        for t in topics
    ]

@router.get("/topics/{topic_id}")
async def get_topic_detail(topic_id: str, db: AsyncSession = Depends(get_db)):
    try:
        t_uuid = uuid.UUID(topic_id)
        res = await db.execute(select(Topic).where(Topic.topic_id == t_uuid))
    except ValueError:
        res = await db.execute(select(Topic).where(Topic.topic_key == topic_id))

    topic = res.scalar_one_or_none()
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")

    # Load concepts
    c_res = await db.execute(select(Concept).where(Concept.topic_id == topic.topic_id))
    concepts = c_res.scalars().all()

    q_res = await db.execute(select(QuestionBank).where(QuestionBank.topic_id == topic.topic_id))
    questions = q_res.scalars().all()

    ch_res = await db.execute(select(PracticalChallenge).where(PracticalChallenge.topic_id == topic.topic_id))
    challenges = ch_res.scalars().all()

    return {
        "topic_id": str(topic.topic_id),
        "topic_key": topic.topic_key,
        "title": topic.title,
        "rubric_version": topic.rubric_version,
        "concepts": [{"concept_id": str(c.concept_id), "concept_key": c.concept_key, "definition": c.definition, "weight": c.weight} for c in concepts],
        "questions": [{"question_id": str(q.question_id), "question_key": q.question_key, "kind": q.kind, "prompt_text": q.prompt_text} for q in questions],
        "challenges": [{"challenge_id": str(ch.challenge_id), "challenge_key": ch.challenge_key, "prompt_text": ch.prompt_text} for ch in challenges]
    }

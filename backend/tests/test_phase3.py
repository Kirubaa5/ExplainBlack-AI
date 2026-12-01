import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy import select
from app.main import app
from app.database.session import get_db
from app.database.base import Base
from app.models.models import Topic, Subject
from app.domain.assessment.question_selector import QuestionSelectionService
import uuid

test_engine = create_async_engine("sqlite+aiosqlite:///:memory:", echo=False)
TestSessionLocal = async_sessionmaker(bind=test_engine, class_=AsyncSession, expire_on_commit=False)

async def override_get_db():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with TestSessionLocal() as session:
        res = await session.execute(select(Subject).where(Subject.subject_key == "python"))
        subj = res.scalar_one_or_none()
        if not subj:
            subj_id = uuid.uuid4()
            topic_id = uuid.uuid4()
            subj = Subject(subject_id=subj_id, subject_key="python", title="Python")
            topic = Topic(topic_id=topic_id, topic_key="python.variables", subject_id=subj_id, title="Variables", rubric_version="1.0.0")
            session.add(subj)
            session.add(topic)
            await session.commit()
        yield session

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

def test_question_selection_service():
    states = [
        {"concept_id": "c1", "label": "DEMONSTRATED", "weight": 1.0, "attempt_count": 0},
        {"concept_id": "c2", "label": "CONTRADICTED", "weight": 2.0, "attempt_count": 0},
        {"concept_id": "c3", "label": "UNCERTAIN", "weight": 1.0, "attempt_count": 1}
    ]
    next_cid = QuestionSelectionService.select_next_concept(states)
    assert next_cid == "c2"

def test_sessions_endpoint_flow():
    response = client.post("/sessions", json={"topic_id": "python.variables", "mode": "TEXT"})
    assert response.status_code == 201
    data = response.json()
    assert "session_id" in data
    session_id = data["session_id"]

    get_resp = client.get(f"/sessions/{session_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["mode"] == "TEXT"

    patch_resp = client.patch(f"/sessions/{session_id}/mode", json={"mode": "VOICE"})
    assert patch_resp.status_code == 200
    assert patch_resp.json()["mode"] == "VOICE"

    complete_resp = client.post(f"/sessions/{session_id}/complete")
    assert complete_resp.status_code == 200
    assert complete_resp.json()["status"] == "COMPLETED"

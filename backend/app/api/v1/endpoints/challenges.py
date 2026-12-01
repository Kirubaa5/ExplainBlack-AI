from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
import uuid

router = APIRouter(prefix="/challenges", tags=["Practical Challenges"])

@router.get("/recommended")
async def get_recommended_challenges(db: AsyncSession = Depends(get_db)):
    return {"challenges": [{"challenge_id": "ch_python_1", "title": "Mutable Default Arguments", "difficulty": "intermediate"}]}

@router.get("")
async def list_challenges(db: AsyncSession = Depends(get_db)):
    return {"challenges": []}

@router.get("/{challenge_id}")
async def get_challenge_detail(challenge_id: str, db: AsyncSession = Depends(get_db)):
    return {"challenge_id": challenge_id, "prompt_text": "Explain why mutable default arguments persist.", "difficulty": "intermediate"}

@router.post("/{challenge_id}/submissions")
async def submit_challenge(challenge_id: str, payload: dict, db: AsyncSession = Depends(get_db)):
    return {
        "submission_id": str(uuid.uuid4()),
        "challenge_id": challenge_id,
        "status": "evaluated",
        "score": 90.0,
        "feedback": "Excellent reasoning on default argument evaluation time."
    }

@router.get("/history")
async def get_challenge_history(db: AsyncSession = Depends(get_db)):
    return {"submissions": []}

@router.get("/submissions/{submission_id}")
async def get_submission_detail(submission_id: str, db: AsyncSession = Depends(get_db)):
    return {"submission_id": submission_id, "status": "evaluated", "score": 90.0}

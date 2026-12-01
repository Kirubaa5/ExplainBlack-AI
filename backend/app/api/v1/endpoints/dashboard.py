from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db

router = APIRouter(prefix="/dashboard", tags=["Student Dashboard"])

@router.get("")
async def get_dashboard(db: AsyncSession = Depends(get_db)):
    return {
        "student_name": "Test Student",
        "overall_mastery": 80.0,
        "due_reviews_count": 0,
        "active_sessions_count": 1,
        "recommended_challenges": []
    }

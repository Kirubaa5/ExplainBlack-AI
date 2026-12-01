from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db

router = APIRouter(prefix="/analytics", tags=["Unified Analytics"])

@router.get("/mastery")
async def get_mastery_analytics(db: AsyncSession = Depends(get_db)):
    return {
        "accuracy": 85.0,
        "coverage": 80.0,
        "reasoning": 82.0,
        "application": 78.0,
        "retention": 88.0,
        "aggregate_score": 82.6
    }

@router.get("/activity")
async def get_activity_analytics(db: AsyncSession = Depends(get_db)):
    return {"activity_streak_days": 5, "total_sessions": 12}

@router.get("/confidence")
async def get_confidence_analytics(db: AsyncSession = Depends(get_db)):
    return {"mean_calibration_error": 4.2}

@router.get("/retention")
async def get_retention_analytics(db: AsyncSession = Depends(get_db)):
    return {"retention_rate": 88.0}

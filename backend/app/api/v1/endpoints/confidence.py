from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db

router = APIRouter(prefix="/confidence", tags=["Confidence Calibration"])

@router.get("/history")
async def get_confidence_history(db: AsyncSession = Depends(get_db)):
    return {"history": []}

@router.get("/topics/{topic_id}")
async def get_topic_confidence(topic_id: str, db: AsyncSession = Depends(get_db)):
    return {"topic_id": topic_id, "trend": "aligned", "mean_calibration_error": 2.5}

@router.get("/summary")
async def get_confidence_summary(db: AsyncSession = Depends(get_db)):
    return {
        "mean_signed_calibration_error": 1.2,
        "mean_absolute_calibration_error": 6.8,
        "valid_comparisons_count": 14,
        "overall_status": "ALIGNED"
    }

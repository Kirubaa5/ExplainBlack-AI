from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.database.session import get_db
from app.core.config import settings

router = APIRouter(tags=["Health & System"])


@router.get("/health/live", status_code=status.HTTP_200_OK)
async def liveness_probe():
    return {"status": "alive"}


@router.get("/health/ready", status_code=status.HTTP_200_OK)
async def readiness_probe(db: AsyncSession = Depends(get_db)):
    try:
        await db.execute(text("SELECT 1"))
        db_status = "connected"
    except Exception as exc:
        db_status = f"disconnected: {exc}"
        return {"status": "not_ready", "database": db_status}, status.HTTP_503_SERVICE_UNAVAILABLE

    return {
        "status": "ready",
        "database": db_status,
        "environment": settings.app_env,
        "primary_provider": settings.primary_llm_provider,
    }


@router.get("/api/v1/system/status", status_code=status.HTTP_200_OK)
async def system_status(db: AsyncSession = Depends(get_db)):
    db_ok = True
    try:
        await db.execute(text("SELECT 1"))
    except Exception:
        db_ok = False

    return {
        "app_name": settings.app_name,
        "environment": settings.app_env,
        "database_connected": db_ok,
        "primary_provider": settings.primary_llm_provider,
        "secondary_provider": settings.secondary_llm_provider,
    }

from fastapi import APIRouter
from app.api.v1.endpoints import (
    health, auth, subjects, assessments, audio, sessions,
    confidence, knowledge, challenges, reviews, dashboard, analytics
)

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(subjects.router)
api_router.include_router(assessments.router)
api_router.include_router(audio.router)
api_router.include_router(sessions.router)
api_router.include_router(confidence.router)
api_router.include_router(knowledge.router)
api_router.include_router(challenges.router)
api_router.include_router(reviews.router)
api_router.include_router(dashboard.router)
api_router.include_router(analytics.router)

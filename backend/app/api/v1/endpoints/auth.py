import uuid
from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException, Response, status
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database.session import get_db
from app.models.models import User, StudentProfile, RefreshToken
from app.core.security import hash_password, verify_password, create_access_token, hash_refresh_token
from app.core.dependencies import get_current_user
from app.core.config import settings
from app.core.exceptions import ExplainBackException

router = APIRouter(prefix="/api/v1", tags=["Authentication & Users"])


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)
    full_name: str = Field(min_length=1, max_length=100)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    user_id: str
    email: str
    full_name: str
    timezone: str
    preferred_mode: str
    created_at: datetime


class UpdateProfileRequest(BaseModel):
    full_name: str | None = Field(default=None, min_length=1, max_length=100)
    timezone: str | None = None
    preferred_mode: str | None = None
    hosted_ai_consent: bool | None = None


@router.post("/auth/register", status_code=status.HTTP_201_CREATED)
async def register(payload: RegisterRequest, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == payload.email))
    if result.scalar_one_or_none():
        raise ExplainBackException("EMAIL_ALREADY_EXISTS", "Email is already registered", 409)

    user = User(
        email=payload.email,
        password_hash=hash_password(payload.password),
        full_name=payload.full_name,
    )
    db.add(user)
    await db.flush()

    profile = StudentProfile(user_id=user.user_id)
    db.add(profile)
    await db.commit()

    return {
        "user_id": str(user.user_id),
        "email": user.email,
        "full_name": user.full_name,
        "created_at": user.created_at,
    }


@router.post("/auth/login")
async def login(payload: LoginRequest, response: Response, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == payload.email))
    user = result.scalar_one_or_none()
    if not user or not verify_password(payload.password, user.password_hash):
        raise ExplainBackException("AUTH_INVALID_CREDENTIALS", "Invalid email or password", 401)

    access_token = create_access_token(str(user.user_id), user.email)
    raw_refresh = str(uuid.uuid4()) + str(uuid.uuid4())
    ref_hash = hash_refresh_token(raw_refresh)
    expires = datetime.now(timezone.utc) + timedelta(days=settings.refresh_token_expire_days)

    ref_token_record = RefreshToken(
        user_id=user.user_id,
        token_hash=ref_hash,
        expires_at=expires,
    )
    db.add(ref_token_record)
    await db.commit()

    response.set_cookie(
        key="refresh_token",
        value=raw_refresh,
        httponly=settings.cookie_httponly,
        secure=settings.cookie_secure,
        samesite=settings.cookie_samesite,
        max_age=settings.refresh_token_expire_days * 86400,
        path="/api/v1/auth",
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": settings.access_token_expire_minutes * 60,
    }


@router.get("/auth/me")
async def get_my_profile(current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(StudentProfile).where(StudentProfile.user_id == current_user.user_id))
    profile = result.scalar_one_or_none()
    return {
        "user_id": str(current_user.user_id),
        "email": current_user.email,
        "full_name": current_user.full_name,
        "timezone": profile.timezone if profile else "Asia/Kolkata",
        "preferred_mode": profile.preferred_mode if profile else "HYBRID",
        "hosted_ai_consent": profile.hosted_ai_consent if profile else True,
        "created_at": current_user.created_at,
    }


@router.patch("/users/me")
async def update_my_profile(
    payload: UpdateProfileRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    if payload.full_name:
        current_user.full_name = payload.full_name

    result = await db.execute(select(StudentProfile).where(StudentProfile.user_id == current_user.user_id))
    profile = result.scalar_one_or_none()
    if profile:
        if payload.timezone:
            profile.timezone = payload.timezone
        if payload.preferred_mode:
            profile.preferred_mode = payload.preferred_mode
        if payload.hosted_ai_consent is not None:
            profile.hosted_ai_consent = payload.hosted_ai_consent

    await db.commit()
    return {"status": "updated"}


@router.delete("/users/me", status_code=status.HTTP_204_NO_CONTENT)
async def delete_my_account(current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    await db.delete(current_user)
    await db.commit()
    return None

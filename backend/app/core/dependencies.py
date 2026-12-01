import uuid
from typing import AsyncGenerator
from fastapi import Depends, Header, Request, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database.session import get_db
from app.core.security import decode_access_token
from app.core.exceptions import ExplainBackException
from app.models.models import User

security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db),
) -> User:
    token = credentials.credentials
    payload = decode_access_token(token)
    user_id_str = payload.get("sub")
    if not user_id_str:
        raise ExplainBackException("INVALID_TOKEN", "Token missing subject", status.HTTP_401_UNAUTHORIZED)

    try:
        user_uuid = uuid.UUID(user_id_str)
    except ValueError:
        raise ExplainBackException("INVALID_TOKEN", "Malformed user identifier in token", status.HTTP_401_UNAUTHORIZED)

    result = await db.execute(select(User).where(User.user_id == user_uuid))
    user = result.scalar_one_or_none()
    if not user:
        raise ExplainBackException("USER_NOT_FOUND", "User no longer exists", status.HTTP_401_UNAUTHORIZED)
    return user

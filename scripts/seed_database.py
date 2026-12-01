import asyncio
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../backend')))
from app.database.session import AsyncSessionLocal
from app.models.models import User, StudentProfile
from app.core.security import hash_password

async def seed_db():
    print("Seeding database...")
    async with AsyncSessionLocal() as session:
        async with session.begin():
            from sqlalchemy import select
            res = await session.execute(select(User).where(User.email == "student@explainback.invalid"))
            user = res.scalar_one_or_none()
            if not user:
                user = User(
                    email="student@explainback.invalid",
                    password_hash=hash_password("securepassword123"),
                    full_name="Test Student"
                )
                session.add(user)
                await session.flush()

                profile = StudentProfile(
                    user_id=user.user_id,
                    timezone="Asia/Kolkata",
                    preferred_mode="HYBRID",
                    hosted_ai_consent=True
                )
                session.add(profile)
                print("Created test student user: student@explainback.invalid")
            else:
                print("Test student user already exists.")
    print("Database seeding completed.")

if __name__ == "__main__":
    asyncio.run(seed_db())

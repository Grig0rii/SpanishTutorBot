from datetime import datetime

from sqlalchemy import select

from app.database.database import session_factory
from app.database.models import User


class UserRepository:

    @staticmethod
    async def get_by_telegram_id(telegram_id: int) -> User | None:
        async with session_factory() as session:

            result = await session.execute(
                select(User).where(
                    User.telegram_id == telegram_id
                )
            )

            return result.scalar_one_or_none()

    @staticmethod
    async def create(
        telegram_id: int,
        username: str | None,
        first_name: str,
    ) -> User:

        async with session_factory() as session:

            user = User(
                telegram_id=telegram_id,
                username=username,
                first_name=first_name,
            )

            session.add(user)

            await session.commit()

            await session.refresh(user)

            return user

    @staticmethod
    async def update_last_seen(user: User):

        async with session_factory() as session:

            db_user = await session.get(
                User,
                user.id,
            )

            if db_user:

                db_user.last_seen = datetime.utcnow()

                await session.commit()

    @staticmethod
    async def finish_registration(
        user: User,
        data: dict,
        notification_time: str | None,
    ):

        async with session_factory() as session:

            db_user = await session.get(
                User,
                user.id,
            )

            if db_user:

                db_user.language = data["language"]
                db_user.level = data["level"]
                db_user.goal = data["goal"]
                db_user.daily_time = data["daily_time"]
                db_user.email = data.get("email")
                db_user.notifications_enabled = data.get(
                    "notifications_enabled",
                    False,
                )
                db_user.notification_time = notification_time
                db_user.is_registered = True

                await session.commit()
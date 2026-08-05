import asyncio

from app.bot import bot, dp
from app.database.database import init_database
from app.handlers.registration_handler import router


async def main():
    dp.include_router(router)

    await init_database()

    print("✅ Database initialized")
    print("🤖 Bot started")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
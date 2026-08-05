import asyncio

from app.bot import bot, dp
from app.database.database import init_database
from app.handlers.registration_handler import router as registration_router
from app.handlers.menu_handler import router as menu_router
from app.handlers.lesson_handler import router as lesson_router
from app.handlers.vocabulary_handler import router as vocabulary_router
from app.handlers.profile_handler import router as profile_router
from app.handlers.settings_handler import router as settings_router

async def main():
    dp.include_router(registration_router)
    dp.include_router(menu_router)
    dp.include_router(lesson_router)
    dp.include_router(vocabulary_router)
    dp.include_router(profile_router)
    dp.include_router(settings_router)

    await init_database()

    print("✅ Database initialized")
    print("🤖 Bot started")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

from aiogram import F, Router
from aiogram.types import Message

from app.database.repository import UserRepository
from app.keyboards.main_menu_keyboard import main_menu
from app.services.lesson_service import LessonService

router = Router()


@router.message(F.text == "📝 Урок")
async def start_lesson(message: Message):
    user = await UserRepository.get_by_telegram_id(message.from_user.id)
    if user is None or not user.is_registered:
        await message.answer(
            "Пожалуйста, начните регистрацию с /start, чтобы получить доступ к урокам."
        )
        return

    lesson_text = LessonService.get_lesson(
        user.level,
        user.language,
    )
    await message.answer(
        lesson_text,
        reply_markup=main_menu,
    )

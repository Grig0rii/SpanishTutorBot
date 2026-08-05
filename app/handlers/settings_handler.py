from aiogram import F, Router
from aiogram.types import Message

from app.database.repository import UserRepository
from app.keyboards.main_menu_keyboard import main_menu
from app.services.lesson_service import LessonService

router = Router()


@router.message(F.text == "⚙️ Настройки")
async def show_settings(message: Message):
    user = await UserRepository.get_by_telegram_id(message.from_user.id)
    if user is None or not user.is_registered:
        await message.answer(
            "Пожалуйста, пройдите регистрацию с /start перед использованием настроек."
        )
        return

    await message.answer(
        "⚙️ Текущие настройки:\n"
        f"Язык интерфейса: {user.language}\n"
        f"Уровень: {LessonService.normalize_level(user.level)}\n"
        f"Цель: {user.goal or 'не указана'}\n"
        f"Почта: {user.email or 'не указана'}\n"
        f"Уведомления: {'включены' if user.notifications_enabled else 'выключены'}\n\n"
        "В будущем здесь можно будет изменить настройки.",
        reply_markup=main_menu,
    )

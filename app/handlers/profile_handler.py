from aiogram import F, Router
from aiogram.types import Message

from app.database.repository import UserRepository
from app.keyboards.main_menu_keyboard import main_menu
from app.services.lesson_service import LessonService

router = Router()


@router.message(F.text == "👤 Профиль")
async def profile(message: Message):
    user = await UserRepository.get_by_telegram_id(message.from_user.id)
    if user is None or not user.is_registered:
        await message.answer(
            "Пожалуйста, начните регистрацию с /start перед использованием профиля."
        )
        return

    await message.answer(
        "👤 Ваш профиль:\n"
        f"Имя: {user.first_name}\n"
        f"Уровень: {LessonService.normalize_level(user.level)}\n"
        f"Цель: {user.goal or 'не указана'}\n"
        f"Время в день: {user.daily_time or 'не указано'} мин\n"
        f"Почта: {user.email or 'не указана'}\n"
        f"Напоминания: {'включены' if user.notifications_enabled else 'выключены'}\n"
        f"Время уведомлений: {user.notification_time or 'не указано'}",
        reply_markup=main_menu,
    )

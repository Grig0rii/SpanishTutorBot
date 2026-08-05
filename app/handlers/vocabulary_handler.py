from aiogram import F, Router
from aiogram.types import Message

from app.database.repository import UserRepository
from app.keyboards.main_menu_keyboard import main_menu
from app.services.lesson_service import LessonService

router = Router()


@router.message(F.text == "📚 Учить слова")
async def study_vocabulary(message: Message):
    user = await UserRepository.get_by_telegram_id(message.from_user.id)
    if user is None or not user.is_registered:
        await message.answer(
            "Пожалуйста, начните регистрацию с /start, чтобы получить доступ к словарю."
        )
        return

    word_pairs = LessonService.get_vocabulary(
        user.level,
        user.language,
    )

    heading = (
        "📚 Слова для вашего уровня:\n\n"
        if user.language == "ru"
        else "📚 Words for your level:\n\n"
    )

    text = heading
    text += "\n".join(
        f"{spanish} — {meaning}" for spanish, meaning in word_pairs
    )
    text += (
        "\n\nПовторяйте эти слова и возвращайтесь в меню."
        if user.language == "ru"
        else "\n\nRepeat these words and return to the menu."
    )

    await message.answer(
        text,
        reply_markup=main_menu,
    )

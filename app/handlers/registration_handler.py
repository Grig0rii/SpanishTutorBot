from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.database.repository import UserRepository
from app.keyboards.main_menu_keyboard import main_menu
from app.keyboards.registration_keyboard import (
    language_keyboard,
    level_keyboard,
    start_keyboard,
)
from app.states.user_states import RegistrationState

router = Router()


@router.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.clear()

    user = await UserRepository.get_by_telegram_id(
        message.from_user.id
    )

    if user is None:
        user = await UserRepository.create(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
        )

    else:
        await UserRepository.update_last_seen(user)

    if user.is_registered:
        await message.answer(
            f"👋 С возвращением, {user.first_name}!",
            reply_markup=main_menu,
        )
        return

    await message.answer(
        "🇪🇸 Добро пожаловать в Spanish Tutor!\n\n"
        "Нажмите кнопку ниже, чтобы начать регистрацию.",
        reply_markup=start_keyboard,
    )


@router.message(F.text == "🚀 Начать")
async def choose_language(
    message: Message,
    state: FSMContext,
):
    await state.set_state(RegistrationState.language)

    await message.answer(
        "🌍 Выберите язык интерфейса:",
        reply_markup=language_keyboard,
    )


@router.message(RegistrationState.language)
async def save_language(
    message: Message,
    state: FSMContext,
):
    if message.text not in (
        "🇷🇺 Русский",
        "🇬🇧 English",
    ):
        await message.answer(
            "Пожалуйста, выберите язык кнопкой ниже."
        )
        return

    language = "ru"

    if message.text == "🇬🇧 English":
        language = "en"

    await state.update_data(language=language)

    await state.set_state(RegistrationState.level)

    await message.answer(
        "📖 Теперь выберите уровень испанского:",
        reply_markup=level_keyboard,
    )


@router.message(RegistrationState.level)
async def save_level(
    message: Message,
    state: FSMContext,
):
    if message.text not in (
        "A1",
        "A2",
        "B1",
        "B2",
        "🤔 Не знаю",
    ):
        await message.answer(
            "Пожалуйста, выберите уровень кнопкой."
        )
        return

    data = await state.get_data()

    language = data["language"]

    level = message.text

    if level == "🤔 Не знаю":
        level = "A1"

    user = await UserRepository.get_by_telegram_id(
        message.from_user.id
    )

    await UserRepository.finish_registration(
        user=user,
        language=language,
        level=level,
    )

    await state.clear()

    await message.answer(
        "🎉 Регистрация завершена!\n\n"
        f"🌍 Язык: {language.upper()}\n"
        f"📖 Уровень: {level}\n\n"
        "Добро пожаловать!",
        reply_markup=main_menu,
    )
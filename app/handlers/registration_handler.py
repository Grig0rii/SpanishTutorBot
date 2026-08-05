from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.database.repository import UserRepository
from app.keyboards.main_menu_keyboard import main_menu
from app.keyboards.registration_keyboard import (
    daily_time_keyboard,
    goal_keyboard,
    language_keyboard,
    level_keyboard,
    notification_time_keyboard,
    notifications_keyboard,
    skip_keyboard,
    start_keyboard,
)
from app.services.registration_service import RegistrationService
from app.states.user_states import RegistrationState

router = Router()


@router.message(CommandStart())
async def start(
    message: Message,
    state: FSMContext,
):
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
        "👋 Добро пожаловать в Spanish Tutor!\n\n"
        "Я помогу вам изучать испанский язык.\n\n"
        "Регистрация займёт меньше минуты.",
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
    if not RegistrationService.validate_language(message.text):
        await message.answer("Пожалуйста, воспользуйтесь кнопками.")
        return

    await state.update_data(
        language=RegistrationService.parse_language(message.text)
    )

    await state.set_state(RegistrationState.level)

    await message.answer(
        "📖 Выберите уровень испанского:",
        reply_markup=level_keyboard,
    )


@router.message(RegistrationState.level)
async def save_level(
    message: Message,
    state: FSMContext,
):
    if not RegistrationService.validate_level(message.text):
        await message.answer("Пожалуйста, воспользуйтесь кнопками.")
        return

    await state.update_data(
        level=RegistrationService.parse_level(message.text)
    )

    await state.set_state(RegistrationState.goal)

    await message.answer(
        "🎯 Для чего вы изучаете испанский?",
        reply_markup=goal_keyboard,
    )


@router.message(RegistrationState.goal)
async def save_goal(
    message: Message,
    state: FSMContext,
):
    if not RegistrationService.validate_goal(message.text):
        await message.answer("Пожалуйста, воспользуйтесь кнопками.")
        return

    await state.update_data(goal=message.text)

    await state.set_state(RegistrationState.daily_time)

    await message.answer(
        "⏳ Сколько времени в день вы готовы уделять обучению?",
        reply_markup=daily_time_keyboard,
    )


@router.message(RegistrationState.daily_time)
async def save_daily_time(
    message: Message,
    state: FSMContext,
):
    if not RegistrationService.validate_daily_time(message.text):
        await message.answer("Пожалуйста, воспользуйтесь кнопками.")
        return

    await state.update_data(
        daily_time=RegistrationService.parse_daily_time(message.text)
    )

    await state.set_state(RegistrationState.email)

    await message.answer(
        "📧 Теперь введите вашу электронную почту.\n\n"
        "Она понадобится для восстановления аккаунта "
        "и получения важных уведомлений.\n\n"
        "Если не хотите её указывать — нажмите "
        "«⏭ Пропустить».",
        reply_markup=skip_keyboard,
    )


@router.message(RegistrationState.email)
async def save_email(
    message: Message,
    state: FSMContext,
):
    if message.text == "⏭ Пропустить":
        await state.update_data(email=None)
        await state.set_state(RegistrationState.notifications)
        await message.answer(
            "🔔 Хотите получать ежедневные напоминания о занятиях?",
            reply_markup=notifications_keyboard,
        )
        return

    if not RegistrationService.validate_email(message.text):
        await message.answer(
            "❌ Пожалуйста, введите корректный email "
            "или нажмите «⏭ Пропустить».",
            reply_markup=skip_keyboard,
        )
        return

    await state.update_data(email=RegistrationService.parse_email(message.text))

    await state.set_state(RegistrationState.notifications)

    await message.answer(
        "🔔 Хотите получать ежедневные напоминания о занятиях?",
        reply_markup=notifications_keyboard,
    )


@router.message(RegistrationState.notifications)
async def save_notifications(
    message: Message,
    state: FSMContext,
):
    if not RegistrationService.validate_notifications(message.text):
        await message.answer("Пожалуйста, воспользуйтесь кнопками.")
        return

    enabled = RegistrationService.parse_notifications(message.text)

    await state.update_data(notifications_enabled=enabled)

    if enabled:
        await state.set_state(RegistrationState.notification_time)
        await message.answer(
            "🕒 Выберите время получения уведомлений.",
            reply_markup=notification_time_keyboard,
        )
        return

    await finish_registration(
        message=message,
        state=state,
        notification_time=None,
    )


@router.message(RegistrationState.notification_time)
async def save_notification_time(
    message: Message,
    state: FSMContext,
):
    if not RegistrationService.validate_notification_time(message.text):
        await message.answer("Пожалуйста, воспользуйтесь кнопками.")
        return

    notification_time = RegistrationService.parse_notification_time(message.text)

    await finish_registration(
        message=message,
        state=state,
        notification_time=notification_time,
    )


async def finish_registration(
    message: Message,
    state: FSMContext,
    notification_time=None,
):
    data = await state.get_data()

    user = await UserRepository.get_by_telegram_id(message.from_user.id)

    await RegistrationService.finish_registration(
        user=user,
        data=data,
        notification_time=notification_time,
    )

    await state.clear()

    text = (
        "🎉 Регистрация успешно завершена!\n\n"
        f"🌍 Язык интерфейса: {data['language'].upper()}\n"
        f"📚 Уровень: {data['level']}\n"
        f"🎯 Цель: {data['goal']}\n"
        f"⏳ Время занятий: {data['daily_time']} минут"
    )

    if data.get("email"):
        text += f"\n📧 Почта: {data['email']}"
    else:
        text += "\n📧 Почта: не указана"

    if data.get("notifications_enabled"):
        text += f"\n🔔 Напоминания: {notification_time}"
    else:
        text += "\n🔕 Напоминания отключены"

    text += "\n\n🇪🇸 Добро пожаловать в Spanish Tutor!"

    await message.answer(
        text,
        reply_markup=main_menu,
    )

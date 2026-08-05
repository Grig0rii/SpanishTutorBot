from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.database.repository import UserRepository
from app.keyboards.main_menu_keyboard import main_menu
from app.services.lesson_service import LessonService
from app.states.user_states import PracticeState

router = Router()


async def require_registered_user(message: Message) -> tuple[bool, object]:
    user = await UserRepository.get_by_telegram_id(message.from_user.id)
    if user is None or not user.is_registered:
        await message.answer(
            "Пожалуйста, начните регистрацию с /start перед использованием меню."
        )
        return False, None
    return True, user


@router.message(F.text == "💬 Практика")
async def start_practice(message: Message, state: FSMContext):
    allowed, user = await require_registered_user(message)
    if not allowed:
        return

    question = LessonService.get_quiz_question(
        user.level,
        user.language,
    )

    await state.set_state(PracticeState.question)
    await state.update_data(
        prompt=question["prompt"],
        answers=question["answers"],
    )

    text = (
        "📝 Практика:\n"
        f"{question['prompt']}\n\n"
        "Напишите ответ:" if user.language == "ru"
        else "📝 Practice:\n"
        f"{question['prompt']}\n\n"
        "Type your answer:"
    )

    await message.answer(text)


@router.message(PracticeState.question)
async def answer_practice(
    message: Message,
    state: FSMContext,
):
    allowed, user = await require_registered_user(message)
    if not allowed:
        await state.clear()
        return

    data = await state.get_data()
    correct_answers = data.get("answers", [])
    user_answer = message.text

    if LessonService.check_answer(user_answer, correct_answers):
        text = (
            "✅ Правильно! Отличная работа."
            if user.language == "ru"
            else "✅ Correct! Great job."
        )
    else:
        answer_list = ", ".join(correct_answers)
        text = (
            "❌ Неправильно. Правильный ответ: "
            f"{answer_list}"
            if user.language == "ru"
            else "❌ Incorrect. The correct answer is: "
            f"{answer_list}"
        )

    await state.clear()
    await message.answer(text, reply_markup=main_menu)


@router.message(F.text == "🗣 Диалоги")
async def show_dialogue(message: Message):
    allowed, user = await require_registered_user(message)
    if not allowed:
        return

    dialogue = LessonService.get_dialogue(
        user.level,
        user.language,
    )

    text = (
        f"🎤 {dialogue['title']}\n\n"
        f"{dialogue['text']}\n\n"
        f"Перевод:\n{dialogue['translation']}"
        if user.language == "ru"
        else f"🎤 {dialogue['title']}\n\n"
        f"{dialogue['text']}\n\n"
        f"Translation:\n{dialogue['translation']}"
    )

    await message.answer(text, reply_markup=main_menu)


@router.message(F.text == "📈 Прогресс")
async def progress(message: Message):
    allowed, user = await require_registered_user(message)
    if not allowed:
        return

    progress_text = await LessonService.get_progress(user)
    await message.answer(
        progress_text,
        reply_markup=main_menu,
    )



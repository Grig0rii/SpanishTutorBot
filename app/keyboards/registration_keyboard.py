from aiogram.types import KeyboardButton
from aiogram.types import ReplyKeyboardMarkup


start_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🚀 Начать")
        ]
    ],
    resize_keyboard=True,
)
goal_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🎒 Учить слова"),
            KeyboardButton(text="🗣 Разговаривать"),
        ],
        [
            KeyboardButton(text="✈️ Путешествия"),
            KeyboardButton(text="💼 Работа"),
        ],
        [
            KeyboardButton(text="🎓 Просто учиться"),
        ],
    ],
    resize_keyboard=True,
)

daily_time_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="10 минут"),
            KeyboardButton(text="20 минут"),
        ],
        [
            KeyboardButton(text="30 минут"),
            KeyboardButton(text="45 минут"),
        ],
        [
            KeyboardButton(text="60 минут"),
        ],
    ],
    resize_keyboard=True,
)

skip_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="⏭ Пропустить"),
        ]
    ],
    resize_keyboard=True,
)

notifications_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Да"),
            KeyboardButton(text="Нет"),
        ]
    ],
    resize_keyboard=True,
)

notification_time_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="08:00"),
            KeyboardButton(text="10:00"),
        ],
        [
            KeyboardButton(text="12:00"),
            KeyboardButton(text="18:00"),
        ],
        [
            KeyboardButton(text="20:00"),
            KeyboardButton(text="22:00"),
        ],
    ],
    resize_keyboard=True,
)
language_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🇷🇺 Русский"),
            KeyboardButton(text="🇬🇧 English"),
        ]
    ],
    resize_keyboard=True,
)

level_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="A1"),
            KeyboardButton(text="A2"),
        ],
        [
            KeyboardButton(text="B1"),
            KeyboardButton(text="B2"),
        ],
        [
            KeyboardButton(text="🤔 Не знаю"),
        ],
    ],
    resize_keyboard=True,
)
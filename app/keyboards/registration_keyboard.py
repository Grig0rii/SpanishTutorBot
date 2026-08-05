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
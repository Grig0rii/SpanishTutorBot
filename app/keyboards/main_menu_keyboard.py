from aiogram.types import KeyboardButton
from aiogram.types import ReplyKeyboardMarkup


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📚 Учить слова"),
            KeyboardButton(text="📝 Урок"),
        ],
        [
            KeyboardButton(text="💬 Практика"),
            KeyboardButton(text="� Диалоги"),
        ],
        [
            KeyboardButton(text="📈 Прогресс"),
            KeyboardButton(text="👤 Профиль"),
        ],
        [
            KeyboardButton(text="⚙️ Настройки"),
        ],
    ],
    resize_keyboard=True,
)

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📚 Учить слова"),
            KeyboardButton(text="📝 Урок")
        ],
        [
            KeyboardButton(text="💬 Практика"),
            KeyboardButton(text="📈 Прогресс")
        ],
        [
            KeyboardButton(text="⚙️ Настройки")
        ]
    ],
    resize_keyboard=True
)
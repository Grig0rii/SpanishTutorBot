import re

from app.database.repository import UserRepository


class RegistrationService:
    LANGUAGE_OPTIONS = {
        "🇷🇺 Русский": "ru",
        "🇬🇧 English": "en",
    }

    LEVEL_OPTIONS = {
        "A1",
        "A2",
        "B1",
        "B2",
        "C1",
        "C2",
        "🤔 Не знаю",
    }

    GOAL_OPTIONS = {
        "🎒 Учить слова",
        "🗣 Разговариваться",
        "✈️ Путешествия",
        "💼 Работа",
        "🎓 Просто учиться",
    }

    DAILY_TIME_OPTIONS = {
        "10 минут": 10,
        "20 минут": 20,
        "30 минут": 30,
        "45 минут": 45,
        "60 минут": 60,
    }

    NOTIFICATIONS_OPTIONS = {
        "Да": True,
        "Нет": False,
    }

    NOTIFICATION_TIME_OPTIONS = {
        "08:00",
        "10:00",
        "12:00",
        "18:00",
        "20:00",
        "22:00",
    }

    EMAIL_PATTERN = re.compile(
        r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    )

    @classmethod
    def validate_language(cls, text: str) -> bool:
        return text in cls.LANGUAGE_OPTIONS

    @classmethod
    def parse_language(cls, text: str) -> str:
        return cls.LANGUAGE_OPTIONS.get(text, "ru")

    @classmethod
    def validate_level(cls, text: str) -> bool:
        return text in cls.LEVEL_OPTIONS

    @classmethod
    def parse_level(cls, text: str) -> str:
        return text

    @classmethod
    def validate_goal(cls, text: str) -> bool:
        return text in cls.GOAL_OPTIONS

    @classmethod
    def validate_daily_time(cls, text: str) -> bool:
        return text in cls.DAILY_TIME_OPTIONS

    @classmethod
    def parse_daily_time(cls, text: str) -> int:
        return cls.DAILY_TIME_OPTIONS[text]

    @classmethod
    def validate_email(cls, text: str) -> bool:
        if text == "⏭ Пропустить":
            return True
        return bool(cls.EMAIL_PATTERN.match(text.strip()))

    @classmethod
    def parse_email(cls, text: str) -> str | None:
        if text == "⏭ Пропустить":
            return None
        return text.strip()

    @classmethod
    def validate_notifications(cls, text: str) -> bool:
        return text in cls.NOTIFICATIONS_OPTIONS

    @classmethod
    def parse_notifications(cls, text: str) -> bool:
        return cls.NOTIFICATIONS_OPTIONS[text]

    @classmethod
    def validate_notification_time(cls, text: str) -> bool:
        return text in cls.NOTIFICATION_TIME_OPTIONS

    @classmethod
    def parse_notification_time(cls, text: str) -> str:
        return text

    @classmethod
    async def finish_registration(
        cls,
        user,
        data: dict,
        notification_time: str | None,
    ):
        await UserRepository.finish_registration(
            user=user,
            data=data,
            notification_time=notification_time,
        )

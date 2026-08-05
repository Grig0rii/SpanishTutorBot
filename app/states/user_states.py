from aiogram.fsm.state import State
from aiogram.fsm.state import StatesGroup


class RegistrationState(StatesGroup):

    language = State()

    level = State()

    goal = State()

    daily_time = State()

    email = State()

    notifications = State()

    notification_time = State()


class PracticeState(StatesGroup):

    question = State()
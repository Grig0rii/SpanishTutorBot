from aiogram.fsm.state import State
from aiogram.fsm.state import StatesGroup


class RegistrationState(StatesGroup):

    language = State()

    level = State()
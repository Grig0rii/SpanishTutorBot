from dataclasses import dataclass
import os

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    bot_token: str
    database_url: str


config = Config(
    bot_token=os.getenv("BOT_TOKEN", ""),
    database_url="sqlite+aiosqlite:///data/database.db",
)
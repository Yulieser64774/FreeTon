import os
from dotenv import load_dotenv
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS","").split(",") if x.strip()]
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/bot.db")
JWT_SECRET = os.getenv("JWT_SECRET", "secret")
ADMIN_API_KEY = os.getenv("ADMIN_API_KEY", "change_this_api_key")

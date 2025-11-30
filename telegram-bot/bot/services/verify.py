from aiogram import Bot
from bot.config import BOT_TOKEN

bot = Bot(token=BOT_TOKEN)

async def is_member_of_channel(tg_id: int, channel_username: str):
    try:
        member = await bot.get_chat_member(chat_id=channel_username, user_id=tg_id)
        status = getattr(member, 'status', None)
        if status in ('creator','administrator','member'):
            return True
        return False
    except Exception:
        return False

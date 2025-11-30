from aiogram import types
from aiogram.dispatcher.middlewares import BaseMiddleware
from bot.utils.rate_limiter import get_limiter

class RateLimitMiddleware(BaseMiddleware):
    async def on_pre_process_update(self, update: types.Update, data: dict):
        tg_id = None
        if update.message:
            tg_id = update.message.from_user.id
        elif update.callback_query:
            tg_id = update.callback_query.from_user.id
        if tg_id:
            limiter = get_limiter(tg_id)
            await limiter.acquire()

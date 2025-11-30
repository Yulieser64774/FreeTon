import logging
from aiogram import Bot, Dispatcher, executor, types
from bot.config import BOT_TOKEN
from bot.services.db import init_db, SessionLocal, User
from bot.handlers.start import cmd_start
from bot.handlers.referrals import referrals_callback
from bot.handlers.tasks import tasks_callback
from bot.handlers.admin import admin_command, admin_metrics
from bot.middlewares import RateLimitMiddleware

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)
dp.middleware.setup(RateLimitMiddleware())

init_db()

@dp.message_handler(commands=['start'])
async def start_handler(message: types.Message):
    await cmd_start(message)

@dp.message_handler(commands=['admin'])
async def admin_handler(message: types.Message):
    await admin_command(message)

@dp.callback_query_handler(lambda c: c.data == 'referrals')
async def cb_referrals(call: types.CallbackQuery):
    await referrals_callback(call)

@dp.callback_query_handler(lambda c: c.data == 'tasks')
async def cb_tasks(call: types.CallbackQuery):
    await tasks_callback(call)

@dp.callback_query_handler(lambda c: c.data == 'admin_metrics')
async def cb_admin_metrics(call: types.CallbackQuery):
    await admin_metrics(call)

@dp.message_handler(commands=['balance'])
async def balance_cmd(message: types.Message):
    session = SessionLocal()
    user = session.query(User).filter(User.tg_id==message.from_user.id).first()
    if not user:
        await message.reply("No estás registrado. /start")
    else:
        await message.reply(f"Tu saldo: {user.balance}")
    session.close()

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)

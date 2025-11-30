from aiogram import types
from bot.services.db import SessionLocal, User
from bot.handlers.start import make_referral_link
from bot.config import BOT_TOKEN
from aiogram import Bot

bot = Bot(token=BOT_TOKEN)

async def referrals_callback(call: types.CallbackQuery):
    session = SessionLocal()
    user = session.query(User).filter(User.tg_id == call.from_user.id).first()
    if not user:
        await call.answer("Usuario no registrado.", show_alert=True)
        session.close()
        return
    refs = session.query(User).filter(User.referrer_id == call.from_user.id).count()
    try:
        me = await bot.get_me()
        bot_username = me.username
    except:
        bot_username = 'yourbot'
    link = make_referral_link(bot_username, call.from_user.id)
    await call.message.edit_text(f"Tienes {refs} referidos.\nTu enlace: {link}")
    session.close()

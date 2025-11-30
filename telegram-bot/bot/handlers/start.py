from aiogram import types
from bot.services.db import SessionLocal, User
from bot.utils.keyboard import main_menu
from bot.services.rewards import add_referral

def register_user(tg_user, ref=None):
    session = SessionLocal()
    user = session.query(User).filter(User.tg_id == tg_user.id).first()
    if not user:
        user = User(
            tg_id=tg_user.id,
            username=tg_user.username,
            first_name=tg_user.first_name,
            last_name=tg_user.last_name,
            referrer_id=ref
        )
        session.add(user)
        session.commit()
        if ref:
            add_referral(referrer_tg_id=ref, referred_tg_id=tg_user.id)
    session.close()
    return user

async def cmd_start(message: types.Message):
    parts = message.text.split()
    ref = None
    if len(parts) > 1:
        payload = parts[1]
        if payload.startswith("r"):
            try:
                ref = int(payload[1:])
            except:
                ref = None
    register_user(message.from_user, ref)
    kb = main_menu()
    await message.answer("¡Bienvenido! Aquí está el menú principal.", reply_markup=kb)

def make_referral_link(bot_username: str, tg_id: int):
    payload = f"r{tg_id}"
    return f"https://t.me/{bot_username}?start={payload}"

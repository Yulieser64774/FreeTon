from aiogram import types
from bot.config import ADMIN_IDS
from bot.utils.keyboard import admin_menu
from bot.services.db import SessionLocal, User, Task

async def admin_command(message: types.Message):
    if message.from_user.id not in ADMIN_IDS:
        await message.reply("Acceso denegado.")
        return
    kb = admin_menu()
    await message.reply("Panel de administración:", reply_markup=kb)

async def admin_metrics(call: types.CallbackQuery):
    if call.from_user.id not in ADMIN_IDS:
        await call.answer("No autorizado", show_alert=True)
        return
    session = SessionLocal()
    total_users = session.query(User).count()
    total_tasks = session.query(Task).count()
    await call.message.edit_text(f"Métricas:\nUsuarios: {total_users}\nTareas: {total_tasks}")
    session.close()

from aiogram import types
from bot.services.db import SessionLocal, Task, TaskCompletion, User
from bot.services.rewards import credit_balance
from bot.services.verify import is_member_of_channel
from decimal import Decimal

async def tasks_callback(call: types.CallbackQuery):
    session = SessionLocal()
    tasks = session.query(Task).filter(Task.active == True).all()
    if not tasks:
        await call.message.edit_text("No hay tareas activas.")
        session.close()
        return
    text = "Tareas activas:\n\n"
    for t in tasks:
        text += f"#{t.id} {t.title} — Recompensa: {t.reward}\n"
    await call.message.edit_text(text)
    session.close()

async def complete_task(message: types.Message, task_id: int):
    session = SessionLocal()
    task = session.query(Task).filter(Task.id == task_id, Task.active == True).first()
    if not task:
        await message.reply("Tarea no encontrada.")
        session.close()
        return
    ok = False
    if task.required_action == "join_channel":
        channel = task.payload.get("channel")
        ok = await is_member_of_channel(message.from_user.id, channel)
    if ok:
        exists = session.query(TaskCompletion).filter(TaskCompletion.task_id==task.id, TaskCompletion.tg_id==message.from_user.id).first()
        if exists:
            await message.reply("Ya completaste esta tarea.")
            session.close()
            return
        tc = TaskCompletion(task_id=task.id, tg_id=message.from_user.id, rewarded=True)
        session.add(tc)
        u = session.query(User).filter(User.tg_id==message.from_user.id).first()
        if u:
            u.balance = (u.balance or 0) + Decimal(task.reward)
        session.commit()
        await message.reply(f"Tarea completada. Has recibido {task.reward}.")
    else:
        await message.reply("No se pudo verificar la tarea. Asegúrate de haberla completado y de que el bot esté en el canal.")
    session.close()

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_menu():
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("Mi saldo", callback_data="balance"),
        InlineKeyboardButton("Referidos", callback_data="referrals"),
    )
    kb.add(
        InlineKeyboardButton("Tareas disponibles", callback_data="tasks")
    )
    return kb

def admin_menu():
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("Ver métricas", callback_data="admin_metrics"))
    kb.add(InlineKeyboardButton("Crear tarea", callback_data="admin_create_task"))
    return kb

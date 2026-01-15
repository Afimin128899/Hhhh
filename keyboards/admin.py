from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def admin_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📊 Статистика", callback_data="admin_stats")],
        [InlineKeyboardButton(text="💸 Заявки на вывод", callback_data="admin_withdraws")],
        [InlineKeyboardButton(text="🔙 В меню", callback_data="menu")],
    ])

def withdrawal_action_kb(withdrawal_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Выплата отправлена", callback_data=f"pay_{withdrawal_id}"),
            InlineKeyboardButton(text="❌ Отклонить", callback_data=f"reject_{withdrawal_id}"),
        ]
    ])

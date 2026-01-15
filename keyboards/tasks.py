from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def check_tasks_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔄 Проверить задания / подписку", callback_data="check_tasks")],
        [InlineKeyboardButton(text="🔙 В меню", callback_data="menu")],
    ])

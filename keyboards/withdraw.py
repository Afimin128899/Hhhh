from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def withdraw_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="⭐ 15", callback_data="wd_15"),
            InlineKeyboardButton(text="⭐ 25", callback_data="wd_25"),
        ],
        [
            InlineKeyboardButton(text="⭐ 50", callback_data="wd_50"),
            InlineKeyboardButton(text="⭐ 100", callback_data="wd_100"),
        ],
        [InlineKeyboardButton(text="🔙 В меню", callback_data="menu")]
    ])

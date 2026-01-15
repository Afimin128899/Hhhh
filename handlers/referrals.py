import asyncio
from aiogram import Router, types
from services.users import get_user
from keyboards import back_to_menu_kb

router = Router()

def _ref_text(user_id: int, username: str, balance, refs: int) -> str:
    link = f"https://t.me/{username}?start={user_id}"
    return (
        "👥 <b>Реферальная система</b>\n\n"
        "Приглашай друзей и получай ⭐\n\n"
        f"👤 Приглашено: <b>{refs}</b>\n"
        f"⭐ Баланс: <b>{balance}</b>\n\n"
        "🎁 <b>Награда:</b> +2 ⭐ за каждого реферала\n\n"
        "🔗 <b>Твоя ссылка:</b>\n"
        f"{link}\n\n"
        "ℹ️ Можно нажать «🔄 Обновить», данные обновятся."
    )

def referrals_kb():
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="🔄 Обновить", callback_data="referrals_refresh")],
        [types.InlineKeyboardButton(text="🔙 В меню", callback_data="menu")],
    ])

async def _render(cb: types.CallbackQuery, bot):
    row = await get_user(cb.from_user.id)
    me = await bot.get_me()
    await cb.message.edit_text(
        _ref_text(cb.from_user.id, me.username, row["balance"], row["referrals_count"]),
        reply_markup=referrals_kb(),
        parse_mode="HTML"
    )

@router.callback_query(lambda c: c.data == "referrals")
async def referrals(cb: types.CallbackQuery, bot):
    await _render(cb, bot)

@router.callback_query(lambda c: c.data == "referrals_refresh")
async def referrals_refresh(cb: types.CallbackQuery, bot):
    await _render(cb, bot)

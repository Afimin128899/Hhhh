from aiogram import Router, types
from services.users import get_user
from keyboards import back_to_menu_kb

router = Router()

@router.callback_query(lambda c: c.data == "profile")
async def profile(cb: types.CallbackQuery, bot):
    row = await get_user(cb.from_user.id)
    if not row:
        await cb.answer("Профиль не найден", show_alert=True)
        return

    me = await bot.get_me()
    ref_link = f"https://t.me/{me.username}?start={cb.from_user.id}"

    text = (
        "👤 <b>Твой профиль</b>\n\n"
        f"🆔 ID: <code>{cb.from_user.id}</code>\n"
        f"⭐ Баланс: <b>{row['balance']}</b>\n"
        f"👥 Рефералов: <b>{row['referrals_count']}</b>\n\n"
        "🎁 <b>Как заработать:</b>\n"
        "• выполняй задания\n"
        "• приглашай друзей (+2 ⭐)\n\n"
        "🔗 <b>Твоя реферальная ссылка:</b>\n"
        f"{ref_link}"
    )

    await cb.message.edit_text(text, reply_markup=back_to_menu_kb(), parse_mode="HTML")

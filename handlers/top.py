from aiogram import Router, types
from services.users import top_referrers
from keyboards import back_to_menu_kb

router = Router()

@router.callback_query(lambda c: c.data == "top_refs")
async def top_refs(cb: types.CallbackQuery):
    rows = await top_referrers(limit=10)
    if not rows:
        await cb.message.edit_text(
            "🏆 <b>ТОП рефералов</b>\n\n"
            "Пока что в рейтинге никого нет.\n"
            "Пригласи друзей и стань первым 👑",
            reply_markup=back_to_menu_kb(),
            parse_mode="HTML"
        )
        return

    medals = ["🥇", "🥈", "🥉"]
    text = "🏆 <b>ТОП рефералов</b>\n\n"
    for i, r in enumerate(rows, 1):
        prefix = medals[i-1] if i <= 3 else f"{i}."
        text += f"{prefix} <code>{r['user_id']}</code> — {r['referrals_count']} 👥\n"

    text += "\nℹ️ Рейтинг обновляется автоматически"
    await cb.message.edit_text(text, reply_markup=back_to_menu_kb(), parse_mode="HTML")

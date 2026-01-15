from aiogram import Router, types
from aiogram.filters import Command
from keyboards import admin_menu
from keyboards.admin import withdrawal_action_kb
from config import ADMIN_IDS, WITHDRAW_CHANNEL_ID
from services.withdrawals import list_pending_withdrawals, mark_paid, mark_rejected
from services.users import ban_user

router = Router()

def is_admin(uid: int) -> bool:
    return uid in ADMIN_IDS

@router.message(Command("admin"))
async def admin_panel(message: types.Message):
    if not is_admin(message.from_user.id):
        return
    await message.answer(
        "⚙️ <b>Админ-панель</b>\n\n"
        "Доступные действия:\n"
        "• 📊 статистика\n"
        "• 💸 выплаты (заявки)\n\n"
        "👇 Выбери:",
        reply_markup=admin_menu(),
        parse_mode="HTML"
    )

@router.callback_query(lambda c: c.data == "admin_stats")
async def admin_stats(cb: types.CallbackQuery):
    if not is_admin(cb.from_user.id):
        return
    # simple stats
    from database import db_pool
    users = await db_pool.fetchval("SELECT COUNT(*) FROM users")
    pending = await db_pool.fetchval("SELECT COUNT(*) FROM withdrawals WHERE status='pending'")
    paid = await db_pool.fetchval("SELECT COUNT(*) FROM withdrawals WHERE status='paid'")
    await cb.message.edit_text(
        "📊 <b>Статистика</b>\n\n"
        f"👥 Пользователей: <b>{users}</b>\n"
        f"💸 Pending заявок: <b>{pending}</b>\n"
        f"✅ Выплачено: <b>{paid}</b>",
        reply_markup=admin_menu(),
        parse_mode="HTML"
    )

@router.callback_query(lambda c: c.data == "admin_withdraws")
async def admin_withdraws(cb: types.CallbackQuery):
    if not is_admin(cb.from_user.id):
        return

    rows = await list_pending_withdrawals()
    if not rows:
        await cb.message.edit_text(
            "💸 <b>Заявки на вывод</b>\n\nСейчас нет заявок, ожидающих обработки.",
            reply_markup=admin_menu(),
            parse_mode="HTML"
        )
        return

    await cb.message.edit_text(
        "💸 <b>Заявки на вывод</b>\n\n"
        "Ниже выведены pending заявки.\n"
        "Нажми «✅ Выплата отправлена» после реальной выплаты.",
        reply_markup=admin_menu(),
        parse_mode="HTML"
    )

    for r in rows:
        await cb.message.answer(
            "🧾 <b>Заявка</b>\n"
            f"ID: <b>#{r['id']}</b>\n"
            f"👤 User: <code>{r['user_id']}</code>\n"
            f"⭐ Amount: <b>{r['amount']}</b>\n"
            f"🕒 {r['created_at']}",
            reply_markup=withdrawal_action_kb(int(r["id"])),
            parse_mode="HTML"
        )

@router.callback_query(lambda c: c.data.startswith("pay_"))
async def admin_pay(cb: types.CallbackQuery, bot):
    if not is_admin(cb.from_user.id):
        return
    wid = int(cb.data.split("_")[1])
    await mark_paid(wid)

    await bot.send_message(
        WITHDRAW_CHANNEL_ID,
        f"✅ <b>Выплата отправлена</b>\n🧾 Заявка: <b>#{wid}</b>",
        parse_mode="HTML"
    )
    await cb.answer("Отмечено как выплачено ✅", show_alert=False)

@router.callback_query(lambda c: c.data.startswith("reject_"))
async def admin_reject(cb: types.CallbackQuery, bot):
    if not is_admin(cb.from_user.id):
        return
    wid = int(cb.data.split("_")[1])
    await mark_rejected(wid)

    await bot.send_message(
        WITHDRAW_CHANNEL_ID,
        f"❌ <b>Заявка отклонена</b>\n🧾 Заявка: <b>#{wid}</b>",
        parse_mode="HTML"
    )
    await cb.answer("Отклонено ❌", show_alert=False)

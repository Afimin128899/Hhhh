from aiogram import Router, types
from keyboards import withdraw_menu, back_to_menu_kb
from services.withdrawals import create_withdrawal
from services.users import get_user
from config import WITHDRAW_CHANNEL_ID

router = Router()

@router.callback_query(lambda c: c.data == "withdraw")
async def withdraw(cb: types.CallbackQuery):
    row = await get_user(cb.from_user.id)
    balance = float(row["balance"]) if row else 0.0

    if balance < 15:
        await cb.message.edit_text(
            "💸 <b>Вывод недоступен</b>\n\n"
            f"Текущий баланс: <b>{balance} ⭐</b>\n"
            "Минимум для вывода: <b>15 ⭐</b>\n\n"
            "📌 Выполняй задания или приглашай друзей",
            reply_markup=back_to_menu_kb(),
            parse_mode="HTML"
        )
        return

    await cb.message.edit_text(
        "💸 <b>Вывод средств</b>\n\n"
        f"Твой баланс: <b>{balance} ⭐</b>\n"
        "Выбери сумму для вывода ниже 👇",
        reply_markup=withdraw_menu(),
        parse_mode="HTML"
    )

@router.callback_query(lambda c: c.data.startswith("wd_"))
async def withdraw_request(cb: types.CallbackQuery, bot):
    amount = int(cb.data.split("_")[1])
    wid = await create_withdrawal(cb.from_user.id, amount)

    await cb.message.edit_text(
        "📤 <b>Заявка отправлена</b>\n\n"
        f"🧾 Номер заявки: <b>#{wid}</b>\n"
        f"⭐ Сумма: <b>{amount}</b>\n\n"
        "⏳ Ожидай подтверждения",
        reply_markup=back_to_menu_kb(),
        parse_mode="HTML"
    )

    # notify channel
    await bot.send_message(
        WITHDRAW_CHANNEL_ID,
        "📤 <b>Заявка на вывод</b>\n"
        f"🧾 Заявка: <b>#{wid}</b>\n"
        f"👤 Пользователь: <code>{cb.from_user.id}</code>\n"
        f"⭐ Сумма: <b>{amount}</b>",
        parse_mode="HTML"
    )

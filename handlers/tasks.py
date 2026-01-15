from aiogram import Router, types
from keyboards import back_to_menu_kb
from keyboards.tasks import check_tasks_kb
from services.subgram import get_sponsors, sponsors_text
from services.flyer_service import get_tasks

router = Router()

@router.callback_query(lambda c: c.data == "tasks")
async def tasks(cb: types.CallbackQuery):
    text = "📌 <b>Задания</b>\n\n"
    kb_rows = []

    sg = await get_sponsors(cb.from_user, cb.message.chat.id)
    if sg and sg.get("status") == "warning":
        sponsors = sg.get("result", {}).get("sponsors", [])
        text += "🔔 <b>Обязательные подписки</b>\n"
        text += "Без них доступ к заработку ограничен 👇\n\n"
        for s in sponsors:
            link = s.get("link")
            title = s.get("title", "Канал")
            if link:
                kb_rows.append([types.InlineKeyboardButton(text=f"🔗 {title}", url=link)])
        text += "\n"

    flyer_tasks = await get_tasks(cb.from_user.id, cb.from_user.language_code, limit=5)
    if flyer_tasks:
        text += "🎯 <b>Дополнительные задания</b>\n"
        for t in flyer_tasks:
            text += f"• {t.get('name','Задание')}\n"
    else:
        text += "📭 <i>Дополнительных заданий сейчас нет</i>\n"
        text += "Зайди позже — они появляются регулярно\n"

    kb_rows.append([types.InlineKeyboardButton(text="🔄 Проверить задания / подписку", callback_data="check_tasks")])
    kb_rows.append([types.InlineKeyboardButton(text="🔙 В меню", callback_data="menu")])

    await cb.message.edit_text(
        text,
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=kb_rows),
        parse_mode="HTML"
    )

@router.callback_query(lambda c: c.data == "check_tasks")
async def check_tasks(cb: types.CallbackQuery, bot):
    await cb.answer("Проверяем…")

    sg = await get_sponsors(cb.from_user, cb.message.chat.id)
    if sg and sg.get("status") == "warning":
        sponsors = sg.get("result", {}).get("sponsors", [])
        kb_rows = []
        for s in sponsors:
            link = s.get("link")
            title = s.get("title", "Канал")
            if link:
                kb_rows.append([types.InlineKeyboardButton(text=title, url=link)])
        kb_rows.append([types.InlineKeyboardButton(text="🔄 Проверить ещё раз", callback_data="check_tasks")])
        kb_rows.append([types.InlineKeyboardButton(text="🔙 В меню", callback_data="menu")])
        await cb.message.edit_text(
            sponsors_text(sponsors),
            reply_markup=types.InlineKeyboardMarkup(inline_keyboard=kb_rows),
            parse_mode="HTML"
        )
        return

    # flyer check is executed in start flow; here we just show confirmation
    await cb.message.edit_text(
        "✅ <b>Проверка завершена</b>\n\n"
        "Если у тебя были обязательные условия — они выполнены.\n"
        "Теперь можешь выполнять задания и зарабатывать ⭐",
        reply_markup=back_to_menu_kb(),
        parse_mode="HTML"
    )

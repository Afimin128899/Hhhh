from aiogram import Router, types
from aiogram.filters import CommandStart
from keyboards import main_menu
from keyboards.tasks import check_tasks_kb
from services.subgram import get_sponsors, sponsors_text
from services.flyer_service import check as flyer_check
from services.referrals import reward_if_eligible
from services.users import ensure_user

router = Router()

@router.message(CommandStart())
async def start(message: types.Message, bot):
    # parse referral
    args = message.text.split()
    referrer_id = None
    if len(args) > 1 and args[1].isdigit():
        rid = int(args[1])
        if rid != message.from_user.id:
            referrer_id = rid

    await ensure_user(message.from_user.id, referrer_id)

    # 1) SubGram first (if requires subscribe - show it)
    sg = await get_sponsors(message.from_user, message.chat.id)
    if sg and sg.get("status") == "warning":
        sponsors = sg.get("result", {}).get("sponsors", [])
        kb_rows = []
        for s in sponsors:
            link = s.get("link")
            title = s.get("title", "Канал")
            if link:
                kb_rows.append([types.InlineKeyboardButton(text=title, url=link)])
        kb = types.InlineKeyboardMarkup(inline_keyboard=kb_rows + [[
            types.InlineKeyboardButton(text="🔄 Проверить задания / подписку", callback_data="check_tasks")
        ]])
        await message.answer(sponsors_text(sponsors), reply_markup=kb, parse_mode="HTML")
        return

    # 2) Flyer check
    ok = await flyer_check(message.from_user.id, message.from_user.language_code)
    if not ok:
        # Flyer will show tasks itself (depending on Flyer behavior)
        return

    # 3) referral reward after checks
    await reward_if_eligible(bot, message.from_user.id)

    await message.answer(
        "👋 <b>Добро пожаловать!</b>\n\n"
        "Здесь ты можешь зарабатывать ⭐:\n"
        "• выполняя задания\n"
        "• подписываясь на каналы\n"
        "• приглашая друзей\n\n"
        "👇 Выбери раздел:",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )

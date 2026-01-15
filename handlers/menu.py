from aiogram import Router, types
from keyboards import main_menu

router = Router()

@router.callback_query(lambda c: c.data == "menu")
async def menu(cb: types.CallbackQuery):
    await cb.message.edit_text(
        "🏠 <b>Главное меню</b>\n\n"
        "📌 Задания — заработок ⭐\n"
        "👤 Профиль — баланс и ссылка\n"
        "👥 Рефералы — статистика и ссылка\n"
        "🏆 ТОП — рейтинг\n"
        "💸 Вывод — заявки\n\n"
        "👇 Выберите пункт:",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )

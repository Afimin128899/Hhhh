import aiohttp
import logging
from aiogram import types
from config import SUBGRAM_API_KEY

SUBGRAM_URL = "https://api.subgram.org/get-sponsors"

async def get_sponsors(user: types.User, chat_id: int) -> dict | None:
    payload = {
        "user_id": user.id,
        "chat_id": chat_id,
        "first_name": user.first_name,
        "username": user.username,
        "language_code": user.language_code,
        "action": "subscribe",
        "get_links": 1,
        "max_sponsors": 5,
    }
    headers = {"Auth": SUBGRAM_API_KEY, "Content-Type": "application/json"}
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(SUBGRAM_URL, json=payload, headers=headers, timeout=10) as r:
                return await r.json()
    except Exception as e:
        logging.error(f"SubGram API error: {e}")
        return None

def sponsors_text(sponsors: list[dict]) -> str:
    text = (
        "🔔 <b>Перед продолжением подпишитесь на каналы</b>

"
        "Это обязательное условие для доступа к заданиям и заработку ⭐

"
    )
    for i, s in enumerate(sponsors, 1):
        text += f"{i}. {s.get('title','Канал')}
"
    text += "\nПосле подписки нажмите «🔄 Проверить задания / подписку»."
    return text

import logging
from flyerapi import Flyer
from config import FLYER_API_KEY

flyer = Flyer(FLYER_API_KEY)

async def check(user_id: int, language_code: str | None) -> bool:
    try:
        return await flyer.check(user_id=user_id, language_code=language_code)
    except Exception as e:
        logging.error(f"Flyer check error: {e}")
        # don't crash bot due to Flyer issues
        return True

async def get_tasks(user_id: int, language_code: str | None, limit: int = 5):
    try:
        return await flyer.get_tasks(user_id, language_code, limit=limit)
    except Exception as e:
        logging.error(f"Flyer get_tasks error: {e}")
        return []

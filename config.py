import os

def _env(name: str, default=None):
    v = os.environ.get(name, default)
    if v is None or v == "":
        raise RuntimeError(f"ENV {name} not set")
    return v

BOT_TOKEN = _env("BOT_TOKEN")
FLYER_API_KEY = _env("FLYER_API_KEY")
SUBGRAM_API_KEY = _env("SUBGRAM_API_KEY")
DATABASE_URL = _env("DATABASE_URL")

# comma-separated admin ids, e.g. "123,456"
ADMIN_IDS = {int(x.strip()) for x in _env("ADMIN_IDS").split(",") if x.strip()}

# Telegram channel/chat id where withdrawal requests + confirmations will be sent
WITHDRAW_CHANNEL_ID = int(_env("WITHDRAW_CHANNEL_ID"))

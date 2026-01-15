# Modular Flyer + SubGram Bot (aiogram 3)

## Run locally
1. Create virtualenv
2. `pip install -r requirements.txt`
3. Export env vars (see below) and run `python bot.py`

## Render
Use **Background Worker** with start command:
`python bot.py`

## ENV (Render -> Environment Variables)
- BOT_TOKEN
- FLYER_API_KEY
- SUBGRAM_API_KEY
- DATABASE_URL
- ADMIN_IDS (comma-separated telegram user ids)
- WITHDRAW_CHANNEL_ID (channel/chat id)

Example:
ADMIN_IDS=123456789,987654321
WITHDRAW_CHANNEL_ID=-1001234567890

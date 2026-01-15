from aiogram import Bot
from database import db_pool

REFERRAL_REWARD = 2  # stars

async def reward_if_eligible(bot: Bot, user_id: int):
    """Reward inviter exactly once, AFTER user passes checks."""
    assert db_pool is not None

    row = await db_pool.fetchrow(
        "SELECT referrer_id, referral_reward_given FROM users WHERE user_id=$1",
        user_id
    )
    if not row:
        return
    referrer_id = row["referrer_id"]
    if not referrer_id or row["referral_reward_given"]:
        return

    await db_pool.execute(
        "UPDATE users SET balance=balance+$1, referrals_count=referrals_count+1 WHERE user_id=$2",
        REFERRAL_REWARD, referrer_id
    )
    await db_pool.execute(
        "UPDATE users SET referral_reward_given=TRUE WHERE user_id=$1",
        user_id
    )

    balance = await db_pool.fetchval("SELECT balance FROM users WHERE user_id=$1", referrer_id)

    try:
        await bot.send_message(
            referrer_id,
            "👥 <b>Новый реферал!</b>\n\n"
            f"🎁 Награда: <b>+{REFERRAL_REWARD} ⭐</b>\n"
            f"⭐ Текущий баланс: <b>{balance}</b>",
            parse_mode="HTML"
        )
    except:
        pass

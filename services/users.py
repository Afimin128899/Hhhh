from database import db_pool

async def ensure_user(user_id: int, referrer_id: int | None = None):
    assert db_pool is not None
    await db_pool.execute(
        "INSERT INTO users (user_id, referrer_id) VALUES ($1,$2) ON CONFLICT (user_id) DO NOTHING",
        user_id, referrer_id
    )

async def get_user(user_id: int):
    assert db_pool is not None
    return await db_pool.fetchrow(
        "SELECT user_id, balance, referrals_count, created_at, is_banned FROM users WHERE user_id=$1",
        user_id
    )

async def is_banned(user_id: int) -> bool:
    assert db_pool is not None
    v = await db_pool.fetchval("SELECT is_banned FROM users WHERE user_id=$1", user_id)
    return bool(v) if v is not None else False

async def ban_user(user_id: int, banned: bool = True):
    assert db_pool is not None
    await db_pool.execute("UPDATE users SET is_banned=$2 WHERE user_id=$1", user_id, banned)

async def top_referrers(limit: int = 10):
    assert db_pool is not None
    return await db_pool.fetch(
        "SELECT user_id, referrals_count FROM users WHERE referrals_count > 0 ORDER BY referrals_count DESC LIMIT $1",
        limit
    )

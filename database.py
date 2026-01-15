import asyncpg
from config import DATABASE_URL

db_pool: asyncpg.pool.Pool | None = None

async def connect_db():
    global db_pool
    db_pool = await asyncpg.create_pool(DATABASE_URL)
    return db_pool

async def init_db():
    assert db_pool is not None, "db_pool is not initialized"

    await db_pool.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id BIGINT PRIMARY KEY,
        referrer_id BIGINT,
        referrals_count INT DEFAULT 0,
        balance NUMERIC(10,2) DEFAULT 0,
        referral_reward_given BOOLEAN DEFAULT FALSE,
        is_banned BOOLEAN DEFAULT FALSE,
        created_at TIMESTAMP DEFAULT NOW()
    );
    """)

    await db_pool.execute("""
    CREATE TABLE IF NOT EXISTS withdrawals (
        id SERIAL PRIMARY KEY,
        user_id BIGINT NOT NULL,
        amount INT NOT NULL,
        status TEXT DEFAULT 'pending',
        created_at TIMESTAMP DEFAULT NOW()
    );
    """)

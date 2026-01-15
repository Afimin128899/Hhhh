from database import db_pool

async def create_withdrawal(user_id: int, amount: int) -> int:
    assert db_pool is not None
    row = await db_pool.fetchrow(
        "INSERT INTO withdrawals (user_id, amount) VALUES ($1,$2) RETURNING id",
        user_id, amount
    )
    return int(row["id"])

async def list_pending_withdrawals():
    assert db_pool is not None
    return await db_pool.fetch(
        "SELECT id, user_id, amount, created_at FROM withdrawals WHERE status='pending' ORDER BY created_at ASC"
    )

async def mark_paid(withdrawal_id: int):
    assert db_pool is not None
    await db_pool.execute(
        "UPDATE withdrawals SET status='paid' WHERE id=$1",
        withdrawal_id
    )

async def mark_rejected(withdrawal_id: int):
    assert db_pool is not None
    await db_pool.execute(
        "UPDATE withdrawals SET status='rejected' WHERE id=$1",
        withdrawal_id
    )

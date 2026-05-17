from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession


async def db_health_check(session: AsyncSession) -> bool:
    result = await session.execute(text("SELECT 1"))
    return result.scalar_one() == 1
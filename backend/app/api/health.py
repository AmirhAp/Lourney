from fastapi import APIRouter, Depends
from app.db.session import get_db_session
from app.db.health import db_health_check
from sqlalchemy.ext.asyncio import AsyncSession


app = APIRouter(prefix="/health", tags=["health"])


@app.get("/app")
def health():
    return {"status": "ok"}


@app.get("/db")
async def check_db_health(session: AsyncSession = Depends(get_db_session)):
    is_healthy = await db_health_check(session)
    return {"database": "OK" if is_healthy else "Error"}

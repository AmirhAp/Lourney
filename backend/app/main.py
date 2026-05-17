from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.health import app as health_router
from app.modules.roadmap.routes import app as roadmap_router
from app.db.session import engine



@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()



app = FastAPI(lifespan=lifespan)

app.include_router(health_router)
app.include_router(roadmap_router)
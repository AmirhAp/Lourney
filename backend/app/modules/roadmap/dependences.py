from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.ai.llms.base_llm import BaseLLM
from app.ai.llms.llm_config import llm_settings
from app.ai.llms.llm_factory import create_llm
from app.db.session import get_db_session
from app.modules.roadmap.repository import RoadmapRepository
from app.modules.roadmap.services import RoadmapService


def get_roadmap_repository(session: AsyncSession = Depends(get_db_session)) -> RoadmapRepository:
    return RoadmapRepository(session=session)


def get_roadmap_llm(
    provider = "openai", 
    model = "gpt-4o-mini"
) -> BaseLLM:
    return create_llm(provider=provider, model=model)


def get_roadmap_service(
    repository: RoadmapRepository = Depends(get_roadmap_repository),
    llm: BaseLLM = Depends(get_roadmap_llm),
) -> RoadmapService:
    return RoadmapService(repository=repository, llm=llm)

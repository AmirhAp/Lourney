from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.roadmap.enum import RoadmapStatus
from app.modules.roadmap.models import RoadmapPrompt


class RoadmapRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create_prompt(self, prompt: str, status: RoadmapStatus) -> RoadmapPrompt:
        item = RoadmapPrompt(prompt=prompt, status=status)
        self.session.add(item)
        await self.session.commit()
        await self.session.refresh(item)
        return item

    async def update_status(
        self,
        item_id: int,
        status: RoadmapStatus,
        answer: str | None = None,
    ) -> RoadmapPrompt:
        result = await self.session.execute(
            select(RoadmapPrompt).where(RoadmapPrompt.id == item_id)
        )
        item = result.scalar_one()
        item.status = status
        if answer is not None:
            item.answer = answer
        await self.session.commit()
        await self.session.refresh(item)
        return item

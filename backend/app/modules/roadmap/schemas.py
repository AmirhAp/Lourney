from pydantic import BaseModel

from app.modules.roadmap.enum import RoadmapStatus


class RoadmapGenerateRequest(BaseModel):
    prompt: str


class RoadmapGenerateResponse(BaseModel):
    answer: str
    status: RoadmapStatus

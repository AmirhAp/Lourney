from fastapi import APIRouter, Depends, HTTPException

from app.modules.roadmap.dependences import get_roadmap_service
from app.modules.roadmap.exceptions import (
    InvalidRoadmapPromptError,
    RoadmapAuthenticationError,
    RoadmapGenerationError,
)
from app.modules.roadmap.schemas import RoadmapGenerateRequest, RoadmapGenerateResponse
from app.modules.roadmap.services import RoadmapService

app = APIRouter(prefix="/roadmap", tags=["roadmap"])


@app.post("/generate", response_model=RoadmapGenerateResponse)
async def generate_roadmap(
    request_body: RoadmapGenerateRequest,
    service: RoadmapService = Depends(get_roadmap_service),
) -> RoadmapGenerateResponse:
    try:
        answer, status = await service.generate_from_prompt(request_body.prompt)
    except InvalidRoadmapPromptError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RoadmapAuthenticationError as exc:
        raise HTTPException(status_code=401, detail=str(exc)) from exc
    except RoadmapGenerationError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    return RoadmapGenerateResponse(answer=answer, status=status)

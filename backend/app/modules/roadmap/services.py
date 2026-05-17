import asyncio

from app.ai.llms.base_llm import BaseLLM
from app.modules.roadmap.enum import RoadmapStatus
from app.modules.roadmap.exceptions import (
    RoadmapAuthenticationError,
    InvalidRoadmapPromptError,
    RoadmapGenerationError,
)
from app.modules.roadmap.repository import RoadmapRepository


class RoadmapService:
    def __init__(self, repository: RoadmapRepository, llm: BaseLLM) -> None:
        self.repository = repository
        self.llm = llm

    async def generate_from_prompt(self, prompt: str) -> tuple[str, RoadmapStatus]:
        item = await self.repository.create_prompt(prompt=prompt, status=RoadmapStatus.SAVED)

        if not prompt.strip():
            await self.repository.update_status(item.id, RoadmapStatus.FAILED)
            raise InvalidRoadmapPromptError("Prompt must not be empty")

        await self.repository.update_status(item.id, RoadmapStatus.PROCESSING)

        try:
            answer = await asyncio.to_thread(self.llm.run, prompt)
            if not answer.strip():
                raise RoadmapGenerationError("LLM returned an empty answer")
        except Exception as exc:
            await self.repository.update_status(item.id, RoadmapStatus.FAILED)
            if isinstance(exc, RoadmapGenerationError):
                raise
            error_message = str(exc).lower()
            if "invalid_api_key" in error_message or "incorrect api key" in error_message:
                raise RoadmapAuthenticationError(
                    "OpenAI authentication failed. Check OPENAI_API_KEY."
                ) from exc
            raise RoadmapGenerationError(f"Failed to generate roadmap response: {exc}") from exc

        await self.repository.update_status(
            item.id,
            RoadmapStatus.PROCESSED,
            answer=answer,
        )
        return answer, RoadmapStatus.PROCESSED

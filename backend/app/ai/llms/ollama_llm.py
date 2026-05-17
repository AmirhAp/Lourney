from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .base_llm import BaseLLM


class OllamaLLM(BaseLLM):
    """Ollama LLM integration."""

    def __init__(
        self,
        model: str = "llama3.2",
        host: str | None = None,
        **config: Any,
    ) -> None:
        self.host = host
        super().__init__(model=model, **config)

    def _initialize_llm(self) -> Any:
        from ollama import Client

        return Client(host=self.host, **self.config)

    def run(self, prompt: str) -> str:
        result = self._llm.generate(model=self.model, prompt=prompt)

        if isinstance(result, Mapping):
            answer = result.get("response", "")
        else:
            answer = getattr(result, "response", "")

        return answer.strip()

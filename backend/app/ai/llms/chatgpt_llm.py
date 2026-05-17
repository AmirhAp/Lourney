from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from .base_llm import BaseLLM


class ChatGPTLLM(BaseLLM):
    """ChatGPT/OpenAI LLM integration."""

    def __init__(
        self,
        model: str = "gpt-4o-mini",
        api_key: str | None = None,
        base_url: str | None = None,
        **config: Any,
    ) -> None:
        self.api_key = api_key or None
        self.base_url = base_url or None
        super().__init__(model=model, **config)

    def _initialize_llm(self) -> Any:
        from openai import OpenAI

        return OpenAI(api_key=self.api_key, base_url=self.base_url, **self.config)

    def run(self, prompt: str) -> str:
        try:
            response = self._llm.responses.create(
                model=self.model,
                input=prompt,
            )
            if getattr(response, "output_text", None):
                return response.output_text.strip()
        except Exception:
            # Fallback to chat completions for compatible or older endpoints.
            pass

        completion = self._llm.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
        )

        choices: Sequence[Any] = getattr(completion, "choices", [])
        if not choices:
            return ""
        message = getattr(choices[0], "message", None)
        content = getattr(message, "content", "") if message is not None else ""
        return content.strip() if isinstance(content, str) else ""

from __future__ import annotations

from typing import Any

from .base_llm import BaseLLM
from .chatgpt_llm import ChatGPTLLM
from .llm_config import llm_settings
from .ollama_llm import OllamaLLM


def create_llm_provider(
    provider: str | None = None,
    model: str | None = None,
    **config: Any,
) -> BaseLLM:
    selected_provider = (provider or llm_settings.LLM_PROVIDER).lower()
    selected_model = model or llm_settings.LLM_MODEL

    if selected_provider in {"chatgpt", "openai"}:
        if not llm_settings.normalized_openai_api_key:
            raise ValueError("OPENAI_API_KEY is required for OpenAI provider")

        return ChatGPTLLM(
            model=selected_model,
            api_key=llm_settings.normalized_openai_api_key,
            base_url=llm_settings.normalized_openai_base_url,
            **config,
        )

    if selected_provider == "ollama":
        return OllamaLLM(
            model=selected_model,
            host=llm_settings.normalized_ollama_host,
            **config,
        )

    raise ValueError(f"Unsupported LLM provider: {selected_provider}")


def create_llm(provider: str | None = None, model: str | None = None, **config: Any) -> BaseLLM:
    return create_llm_provider(provider=provider, model=model, **config)

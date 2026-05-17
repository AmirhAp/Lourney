from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class BaseLLM(ABC):
    """Abstract base class for any LLM provider integration."""

    def __init__(self, model: str, **config: Any) -> None:
        self.model = model
        self.config = config
        self._llm = self._initialize_llm()

    @abstractmethod
    def _initialize_llm(self) -> Any:
        """Build and return the provider-specific LLM client."""

    @abstractmethod
    def run(self, prompt: str) -> str:
        """Run one prompt against the provider and return text output."""

    def get_llm(self) -> Any:
        """Return the initialized LLM object for use in other files."""
        return self._llm

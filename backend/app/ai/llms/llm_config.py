from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[4]


class LLMSettings(BaseSettings):
    LLM_PROVIDER: str = "ollama"
    LLM_MODEL: str = "llama3.2"

    OPENAI_API_KEY: str | None = None
    OPENAI_BASE_URL: str | None = None

    OLLAMA_HOST: str = "http://127.0.0.1:11434"

    @property
    def normalized_openai_api_key(self) -> str | None:
        if not self.OPENAI_API_KEY:
            return None
        value = self.OPENAI_API_KEY.strip().strip('"').strip("'")
        return value or None

    @property
    def normalized_openai_base_url(self) -> str | None:
        if not self.OPENAI_BASE_URL:
            return None
        value = self.OPENAI_BASE_URL.strip().strip('"').strip("'")
        return value or None

    @property
    def normalized_ollama_host(self) -> str:
        return self.OLLAMA_HOST.strip().strip('"').strip("'")

    model_config = SettingsConfigDict(
        env_file=f"{ROOT_DIR}/.env",
        extra="ignore"
    )


llm_settings = LLMSettings()

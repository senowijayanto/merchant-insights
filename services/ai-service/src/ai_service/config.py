from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Semua konfigurasi dibaca dari environment / .env.

    Ganti provider LLM cukup dengan mengubah LLM_BASE_URL, LLM_API_KEY, dan LLM_MODEL.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    llm_base_url: str = "https://api.groq.com/openai/v1"
    llm_api_key: str = ""
    llm_model: str = "openai/gpt-oss-120b"
    llm_timeout_seconds: float = 30.0
    merchant_api_url: str = "http://localhost:8080"


@lru_cache
def get_settings() -> Settings:
    return Settings()

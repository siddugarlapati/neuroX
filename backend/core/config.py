from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    PROJECT_NAME: str = "NeuroX"
    VERSION: str = "0.2.0"
    DATABASE_URL: str = "sqlite:///./neurox.db"
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "qwen2.5:7b"
    NEUROX_API_KEY: SecretStr
    NEUROX_USER_ID: int = Field(default=1, gt=0)
    CORS_ORIGINS: list[str] = ["http://localhost:3000"]
    OLLAMA_TIMEOUT_SECONDS: float = Field(default=60, gt=0, le=300)

settings = Settings()
if len(settings.NEUROX_API_KEY.get_secret_value()) < 32:
    raise ValueError("NEUROX_API_KEY must contain at least 32 characters")

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    openai_api_key: str = Field(..., env="OPENAI_API_KEY")
    ndee_host: str = Field(default="http://localhost:8080")
    ndee_collection: str = Field(default="skillbridge_docs")
    ndee_dimension: int = Field(default=384)
    top_k: int = Field(default=5)

    # ✅ Pydantic v2 style config (replaces the old `class Config`)
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
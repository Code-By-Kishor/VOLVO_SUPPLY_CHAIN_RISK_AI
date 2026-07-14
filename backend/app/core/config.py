from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')
    app_name: str = 'Volvo Supply Chain Risk AI'
    database_url: str = Field(default='sqlite:///./supply_chain.db', alias='DATABASE_URL')
    openai_api_key: str | None = Field(default=None, alias='OPENAI_API_KEY')
    anthropic_api_key: str | None = Field(default=None, alias='ANTHROPIC_API_KEY')

@lru_cache
def get_settings() -> Settings:
    return Settings()

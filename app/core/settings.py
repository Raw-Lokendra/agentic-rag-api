from pydantic_settings import BaseSettings, SettingsConfigDict
import os

class Settings(BaseSettings):
    app_name: str
    environment: str
    openai_api_key: str
    openai_base_url:str
    openai_model: str
    use_mock_openai:bool
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )
settings= Settings()

print("==============")
print(settings.model_dump())
print("==============")


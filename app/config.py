from pydantic_settings import SettingsConfigDict , BaseSettings

class Settings(BaseSettings):
    app_name: str = ""
    DATABASE_URL: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

settings = Settings()
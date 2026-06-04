from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    afdian_user_id: str | None = None
    afdian_token: str | None = None
    app_host: str = "127.0.0.1"
    app_port: int = 8000
    webhook_path: str = "/api/afdian/hook"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()

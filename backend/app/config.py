from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Healthcare Assistant"
    debug: bool = False
    frontend_url: str = "http://localhost:5173"
    database_url: str = "sqlite:///./healthcare.db"
    secret_key: str = "change-me"
    access_token_expire_minutes: int = 60

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()

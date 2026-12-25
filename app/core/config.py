from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "AI ContractGuard"
    app_version: str = "0.1.0"
    app_env: str = "development"
    debug: bool = False


settings = Settings()

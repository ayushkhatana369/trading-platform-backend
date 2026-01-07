from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application configuration settings.
    """

    # Application info
    app_name: str = "Algorithmic Trading Platform"
    app_version: str = "0.1.0"

    # Environment
    environment: str = "development"

    # Database
    database_url: str = "sqlite:///./trading.db"

    model_config = {
        "env_file": ".env",
        "extra": "ignore",
    }


settings = Settings()

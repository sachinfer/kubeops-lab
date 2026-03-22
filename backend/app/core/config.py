from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "KubeOps Lab"
    APP_ENV: str = "development"
    APP_DEBUG: bool = True

    POSTGRES_SERVER: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "kubeops_lab"
    POSTGRES_USER: str = "kubeops"
    POSTGRES_PASSWORD: str = "kubeops123"

    DATABASE_URL: str = "postgresql://kubeops:kubeops123@localhost:5432/kubeops_lab"

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)


settings = Settings()
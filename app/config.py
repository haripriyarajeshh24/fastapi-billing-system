from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    DB_USER: str
    DB_PASSWORD: str
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str

    MAIL_USERNAME: str
    MAIL_PASSWORD: str
    MAIL_FROM: str

    model_config = SettingsConfigDict(
        env_file=".env"
    )

settings = Settings()
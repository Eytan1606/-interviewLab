from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)

    database_url: str = Field(default="postgresql+psycopg://interviewlab:interviewlab@db:5432/interviewlab", alias="DATABASE_URL")
    jwt_secret: str = Field(default="dev_secret_change_me", alias="JWT_SECRET")
    jwt_alg: str = Field(default="HS256", alias="JWT_ALG")
    access_token_expire_minutes: int = Field(default=60, alias="ACCESS_TOKEN_EXPIRE_MINUTES")
    admin_email: str = Field(default="admin@example.com", alias="ADMIN_EMAIL")
    admin_password: str = Field(default="adminadmin", alias="ADMIN_PASSWORD")

settings = Settings()

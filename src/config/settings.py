from pydantic_settings import BaseSettings
from pydantic import Field
from pathlib import Path

class Settings(BaseSettings):
    DATABASE_URL: str = Field(..., env="DATABASE_URL")
    SECRET_KEY: str = Field(..., env="SECRET_KEY")
    ALGORITHM: str = Field("HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(60, env="ACCESS_TOKEN_EXPIRE_MINUTES")
    UPLOAD_DIR: Path = Field(Path("src/uploads"), env="UPLOAD_DIR")
    MAX_UPLOAD_SIZE: int = Field(10_485_760, env="MAX_UPLOAD_SIZE")

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
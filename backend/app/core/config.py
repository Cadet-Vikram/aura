import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Connecting the Dots"
    # POSTGRES_SERVER: str = os.getenv("POSTGRES_SERVER", "localhost")
    # POSTGRES_USER: str = os.getenv("POSTGRES_USER", "postgres")
    # POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "changeme")
    # POSTGRES_DB: str = os.getenv("POSTGRES_DB", "app")
    # SQLALCHEMY_DATABASE_URI: str | None = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_SERVER}/{POSTGRES_DB}"
    
    # For MVP/Dev we might default to SQLite if Postgres is not set up, but let's stick to the plan.
    # We will use env vars in real env.

    class Config:
        case_sensitive = True

settings = Settings()

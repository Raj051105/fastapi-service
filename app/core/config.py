import logging
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "fastapi-agent-service"
    API_V1_STR: str = "/api/v1"
    LOG_LEVEL: str = "INFO"

    class Config:
        case_sensitive = True

settings = Settings()

# Basic logging configuration
logging.basicConfig(
    level=settings.LOG_LEVEL,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

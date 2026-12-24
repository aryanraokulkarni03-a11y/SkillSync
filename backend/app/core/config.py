import secrets
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
import logging
import json
import sys


class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_obj = {
            "timestamp": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "message": record.getMessage(),
            "logger": record.name,
            "path": getattr(record, "path", "unknown"),
        }
        if hasattr(record, "request_id"):
            log_obj["request_id"] = record.request_id
        if hasattr(record, "duration"):
            log_obj["duration"] = record.duration
            
        return json.dumps(log_obj)

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    MONGODB_URI: str = ""
    API_TITLE: str = "SkillSync peer matching API"
    API_VERSION: str = "1.0.0"
    CORS_ORIGINS: str = "http://localhost:3000,http://127.0.0.1:3000"
    LOG_LEVEL: str = "INFO"
    # A local reviewer can use matching without configuring authentication.
    SECRET_KEY: str = Field(default_factory=lambda: secrets.token_urlsafe(32), min_length=32, repr=False)
    DEMO_EMAIL: str = ""
    DEMO_PASSWORD: str = Field(default="", repr=False)
    ALGORITHM: str = "HS256"


settings = Settings()

def setup_logging():
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JSONFormatter())
    
    root_logger = logging.getLogger()
    root_logger.handlers = [handler]
    root_logger.setLevel(settings.LOG_LEVEL)
    
    # Quiet down some noisy libraries
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
